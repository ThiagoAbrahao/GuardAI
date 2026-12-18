import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from agent import app


class TestFazerLoginWithMockedDatabase(unittest.TestCase):
    """Unit tests for fazer_login using a mocked SQLite connection."""

    @patch("agent.app.sqlite3.connect")
    def test_login_success_returns_acesso_permitido(self, mock_connect):
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_cursor.fetchone.return_value = (1, "alice", "senha123")
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn

        result = app.fazer_login("alice", "senha123")

        self.assertEqual(result, "Acesso Permitido!")
        mock_connect.assert_called_once_with("banco_de_dados.db")
        mock_conn.cursor.assert_called_once_with()
        mock_cursor.execute.assert_called_once()
        mock_cursor.fetchone.assert_called_once_with()
        mock_conn.close.assert_called_once_with()

    @patch("agent.app.sqlite3.connect")
    def test_login_failure_returns_acesso_negado(self, mock_connect):
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_cursor.fetchone.return_value = None
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn

        result = app.fazer_login("alice", "senha_errada")

        self.assertEqual(result, "Acesso Negado.")
        mock_connect.assert_called_once_with("banco_de_dados.db")
        mock_cursor.execute.assert_called_once()
        mock_cursor.fetchone.assert_called_once_with()
        mock_conn.close.assert_called_once_with()

    @patch("agent.app.sqlite3.connect")
    def test_database_error_propagates(self, mock_connect):
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_cursor.execute.side_effect = sqlite3.OperationalError("no such table: usuarios")
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn

        with self.assertRaises(sqlite3.OperationalError):
            app.fazer_login("alice", "senha123")


class TestFazerLoginWithSQLiteDatabase(unittest.TestCase):
    """Tests for fazer_login against an isolated temporary SQLite database."""

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.temp_dir.name) / "test_banco_de_dados.db"
        self._real_connect = sqlite3.connect

        conn = self._real_connect(self.db_path)
        try:
            conn.execute(
                """
                CREATE TABLE usuarios (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT NOT NULL,
                    password TEXT NOT NULL
                )
                """
            )
            conn.executemany(
                "INSERT INTO usuarios (username, password) VALUES (?, ?)",
                [
                    ("alice", "senha123"),
                    ("bob", "Secr3t!"),
                ],
            )
            conn.commit()
        finally:
            conn.close()

        def connect_to_temp_db(database, *args, **kwargs):
            self.assertEqual(database, "banco_de_dados.db")
            return self._real_connect(self.db_path, *args, **kwargs)

        self.connect_patcher = patch("agent.app.sqlite3.connect", side_effect=connect_to_temp_db)
        self.connect_patcher.start()

    def tearDown(self):
        self.connect_patcher.stop()
        self.temp_dir.cleanup()

    def test_valid_credentials_grant_access(self):
        self.assertEqual(app.fazer_login("alice", "senha123"), "Acesso Permitido!")
        self.assertEqual(app.fazer_login("bob", "Secr3t!"), "Acesso Permitido!")

    def test_invalid_password_denies_access(self):
        self.assertEqual(app.fazer_login("alice", "errada"), "Acesso Negado.")

    def test_sql_injection_like_username_is_treated_as_data(self):
        injected_username = "alice' OR '1'='1"
        self.assertEqual(
            app.fazer_login(injected_username, "qualquer"),
            "Acesso Negado.",
        )

    def test_nonexistent_user_denies_access(self):
        self.assertEqual(app.fazer_login("desconhecido", "senha123"), "Acesso Negado.")

    def test_mismatched_user_and_password_denies_access(self):
        self.assertEqual(app.fazer_login("alice", "Secr3t!"), "Acesso Negado.")

    def test_empty_credentials_deny_access(self):
        cases = [
            ("", ""),
            ("alice", ""),
            ("", "senha123"),
        ]
        for username, password in cases:
            with self.subTest(username=username, password=password):
                self.assertEqual(app.fazer_login(username, password), "Acesso Negado.")

    def test_credentials_are_case_sensitive(self):
        cases = [
            ("ALICE", "senha123"),
            ("alice", "SENHA123"),
            ("Alice", "Senha123"),
        ]
        for username, password in cases:
            with self.subTest(username=username, password=password):
                self.assertEqual(app.fazer_login(username, password), "Acesso Negado.")

    def test_whitespace_padded_credentials_deny_access(self):
        cases = [
            (" alice", "senha123"),
            ("alice ", "senha123"),
            ("alice", " senha123"),
            ("alice", "senha123 "),
        ]
        for username, password in cases:
            with self.subTest(username=username, password=password):
                self.assertEqual(app.fazer_login(username, password), "Acesso Negado.")

    def test_empty_usuarios_table_denies_access(self):
        conn = self._real_connect(self.db_path)
        try:
            conn.execute("DELETE FROM usuarios")
            conn.commit()
        finally:
            conn.close()

        self.assertEqual(app.fazer_login("alice", "senha123"), "Acesso Negado.")


if __name__ == "__main__":
    unittest.main()
