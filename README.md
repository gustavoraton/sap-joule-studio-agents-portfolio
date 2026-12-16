# Agentes de IA e Integrações — SAP Joule Studio

Repositório com a arquitetura, prompts e configurações de integração (MCP + APIs OData) desenvolvidos no **SAP Joule Studio** dentro da abordagem **Clean Core**.

## Projetos incluídos

### 1. Agente de Consulta de Faturamento (SAP S/4HANA Cloud)
- **Objetivo:** Consultar status de faturas e dados de clientes em linguagem natural.
- **Integração:** Servidor **MCP (Model Context Protocol)** conectado às APIs OData públicas do SAP S/4HANA Cloud.
- **Arquivos:** Veja a pasta `/01-agente-faturamento-s4hana`.

### 2. Extensão de Assistente Padrão SAP
- **Objetivo:** Adicionar regras de negócio customizadas e pós-processamento sem alterar o core da SAP.
- **Arquivos:** Veja a pasta `/02-extensao-assistente-sap`.

## Tecnologias utilizadas
- SAP BTP & SAP Joule Studio
- Model Context Protocol (MCP)
- APIs OData (SAP S/4HANA Cloud Public Edition)
- Engenharia de Prompt e Clean Core Extensions
