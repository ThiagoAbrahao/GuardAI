# Security Basics and Best Practices

Base de conhecimento defensiva para o agente `dio-agent-safe` auditar falhas, identificar causas raiz, propor melhorias arquiteturais e orientar mitigações seguras em código, APIs, servidores Linux e ambientes self-hosted.

## 1. Princípios de Análise e Resposta

- Priorize sempre defesa, prevenção e redução de superfície de ataque; não gere payloads ofensivos, exploits, scripts de brute-force ou técnicas de evasão.
- Separe claramente:
  - **Diagnóstico:** o que está errado, onde ocorre e qual o impacto em confidencialidade, integridade ou disponibilidade.
  - **Contenção imediata:** ajustes rápidos sem quebrar o serviço.
  - **Correção estrutural:** mudanças de código, configuração ou arquitetura na causa raiz.
  - **Verificação:** comandos seguros ou checagens objetivas para confirmar que a falha foi mitigada.
- Declare suposições quando faltarem logs, versões, rotas ou topologia de rede.

## 2. Autenticação, Sessão e Controle de Acesso

- Aplique o princípio do menor privilégio em usuários do SO, contas de serviço, tokens de API e bancos de dados.
- Exija MFA em painéis administrativos e prefira autenticação por chave SSH em vez de senha.
- Valide autorização no servidor em toda rota e consulta a recursos (evitando IDOR, BOLA e escalonamento de privilégio).
- Use hashing forte para senhas (Argon2id ou bcrypt), tokens de curta duração e revogação explícita de sessão.

## 3. Validação de Entrada e Higiene de Código

- Use consultas parametrizadas ou prepared statements; nunca concatene entrada do usuário em SQL, comandos de shell, LDAP ou templates.
- Aplique encoding contextual na saída e validação estrita por allowlist em caminhos de arquivo, URLs de redirecionamento, webhooks e deserialização.
- Evite `eval`, `exec`, `pickle` em dados não confiáveis e funções de comando com shell habilitado sem sanitização rigorosa.
- Mantenha dependências atualizadas, revise pacotes transitivos e audite lockfiles antes de publicar.

## 4. Segredos, Configuração e Transporte

- Armazene credenciais, chaves privadas e segredos em variáveis de ambiente ou cofres dedicados; nunca em código-fonte, commits, logs ou bundles client-side.
- Desative modo debug, stack traces verbosos, endpoints de diagnóstico abertos e listagem de diretórios em produção.
- Exija TLS 1.2+ com HSTS, políticas CORS restritivas e cookies com `HttpOnly`, `Secure` e `SameSite`.

## 5. Infraestrutura, Containers e Ambientes Self-Hosted

- Mantenha firewall em modo default-deny (ex.: `ufw` ou `nftables`), expondo apenas as portas estritamente necessárias.
- Restrinja SSH administrativo (rede privada/VPN, allowlist de IP, bloqueio de root por senha e rate limiting com `fail2ban`).
- Execute serviços e containers com usuário não-root, filesystem somente leitura quando possível, capabilities mínimas e limites de recursos.
- Documente passos de rollback e garanta backups testados antes de alterar firewall, DNS, TLS ou parâmetros de kernel.

## 6. Observabilidade, Logs e Resposta a Incidentes

- Registre autenticações, falhas de autorização, bloqueios de firewall e erros críticos com timestamp e ID de correlação.
- Redija PII, senhas, cookies e tokens antes de persistir ou enviar logs ao agente.
- Configure alertas para falhas repetidas de login, conexões de saída inesperadas, alterações de configuração e desvios de integridade.