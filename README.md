# BarberHub

Plataforma SaaS modular para gestão de barbearias. Cada estabelecimento opera em um ambiente isolado (multi-tenant) e contrata os módulos de acordo com a sua necessidade, além de oferecer um Portal do Profissional responsivo para barbeiros acompanharem agenda e atendimentos.

## Stack

- **Back-end:** Python, Django, Django REST Framework
- **Front-end:** React, TypeScript
- **Infra:** Docker, CI/CD (em `infra/`)

## Estrutura do repositório

```text
barberhub/
├── backend/              # API em Django + DRF
│   ├── config/           # settings, urls, wsgi/asgi
│   ├── apps/
│   │   ├── core/         # autenticação, usuários, tenants e permissões
│   │   ├── pdv/          # vendas, caixa e pagamentos
│   │   ├── agenda/       # agendamentos, profissionais e disponibilidade
│   │   ├── site/         # presença digital e página pública da barbearia
│   │   ├── ia/           # atendimento automatizado e WhatsApp
│   │   ├── gestao/       # financeiro, estoque, comissões e relatórios
│   │   └── club/         # planos recorrentes para clientes
│   ├── manage.py
│   └── requirements.txt
├── frontend/             # SPA em React + TypeScript
│   └── src/
│       ├── app/          # rotas, providers e layout base
│       ├── modules/      # espelho dos módulos do back-end
│       └── shared/       # componentes, hooks, cliente HTTP e tipos
├── docs/                 # documentação técnica e ADRs
└── infra/                # ambiente local, scripts e pipelines