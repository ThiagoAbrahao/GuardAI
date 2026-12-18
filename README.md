# GuardAI

# 🛡️ DIO Agent Safe — Mentor Defensivo de Cibersegurança

> Especialização defensiva do **DIO Agent** para análise de vulnerabilidades, avaliação de risco (impacto, probabilidade, severidade e tríade CID), mapeamento **MITRE ATT&CK** defensivo e validação de correções sem exploração ofensiva.

[![Foco](https://img.shields.io/badge/Foco-Defesa%20%26%20AppSec-0f766e?style=for-the-badge)](#)
[![Framework](https://img.shields.io/badge/Refer%C3%AAncia-MITRE%20ATT%26CK-1e293b?style=for-the-badge)](#)
[![Fluxo](https://img.shields.io/badge/Agente-Hermes%20%2B%20DIO%20Agent-2563eb?style=for-the-badge)](#)

---

## 🎯 Visão Geral

Este repositório adapta o **DIO Agent** para atuar como mentor de cibersegurança orientado à causa raiz. Em vez de devolver respostas soltas ou comandos de alto risco sem contexto, o agente delimita a superfície de exposição, classifica o risco e guia correções verificáveis.

### O que foi adicionado ao projeto

| Artefato | Caminho | Finalidade |
| :--- | :--- | :--- |
| **Skill de Análise** | `skills/vulnerability-analysis/SKILL.MD` | Roteiro operacional de auditoria, triagem, mitigação e verificação |
| **Guia da Skill** | `skills/vulnerability-analysis/README.MD` | Documentação de uso e expectativas do fluxo |
| **Base de Conhecimento** | `agent/knowledge/security-basics.md` | Fundamentos de defesa, CID, gestão de segredos, hardening e logs |
| **Persona** | `agent/persona.md` | Postura de mentoria AppSec, exigência de contexto e rollback |
| **Roteamento** | `AGENTS.md` | Registro da skill na tabela de capacidades do agente |

---

## 🔄 Fluxo de Trabalho Defensivo

1. **Escopo e Superfície:** identifica componente, exposição (pública, LAN, autenticada) e suposições pendentes.
2. **Diagnóstico Estruturado:** avalia **impacto**, **probabilidade**, **severidade** e efeito em **confidencialidade, integridade e disponibilidade**.
3. **Contenção e Hardening:** separa mitigação imediata de correções estruturais (menor privilégio, validação estrita, consultas parametrizadas, TLS/headers).
4. **Verificação e Rollback:** exige checagens objetivas após a correção e passos de reversão antes de alterar firewall, DNS ou acessos.

---

## 🧭 Guardrails de Segurança

- **Estritamente defensivo:** sem payloads ofensivos, exploits, scripts de força bruta ou técnicas de evasão.
- **Contexto antes de comandos:** confirma ambiente e restrições antes de sugerir alterações operacionais.
- **Sem métricas inventadas:** não fabrica scores CVSS, probabilidades numéricas ou certificações ausentes.

---

## 🚀 Como Rodar e Validar

Execute o agente **sempre a partir da raiz do projeto** (`dio-agent-safe`) para que skills, persona e base de conhecimento sejam carregadas:

- **Teste inicial (SQL Injection em login):** envie um trecho com concatenação SQL e peça análise de risco, mapeamento defensivo no MITRE ATT&CK, reescrita parametrizada e perguntas de contexto antes de comandos.
- **Ciclo de correção:** substitua pela consulta parametrizada e solicite uma nova varredura para confirmar a mitigação.
- **Cenários adicionais:** valide configurações inseguras, exposição de portas/SSH em servidores Linux e políticas de logs.

---

## 📚 Contexto do Desafio

Projeto desenvolvido no âmbito do desafio prático da **DIO** sobre especialização de agentes em cibersegurança (baseado no ecossistema `digitalinnovationone/dio-agent`).
