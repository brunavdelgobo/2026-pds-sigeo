# SIGEO: Sistema de Gerenciamento de Empréstimos de Objetos

Sistema web responsivo desenvolvido para centralizar, automatizar e rastrear o gerenciamento de empréstimos e devoluções de objetos do **IFPR – Centro de Referência Ponta Grossa**.

**Disciplina:** Projeto e Desenvolvimento de Sistemas (PDS) · IFPR – Centro de Referência Ponta Grossa · 2026  
**Curso:** Técnico em Informática Integrado ao Ensino Médio  
**Orientador:** Prof. Dr. João Henrique Berssanette (GitHub: `@Profe-Berssa-IFPR`)

---

## 👥 Equipe

| Nome | GitHub | Função no projeto |
| :--- | :--- | :--- |
| **Bruna Vitória de Melo Delgobo** | [@brunavdelgobo](https://github.com/brunavdelgobo) | Back-end / Diagramação |
| **Eloah Spinelli** | [@eloah-spinafre](https://github.com/eloah-spinafre) | Banco de dados / Documentação |
| **Lucky Tobias** | [@luckzilla](https://github.com/luckzilla) | Front-end / Documentação |

---

## 🔗 Links do Projeto

| Recurso | Link / Localização |
| :--- | :--- |
| 📄 **Documentação Final (.docx e .pdf)** | [`docs/E6-entrega-final/`](./docs/E6-entrega-final/) (ou [Acesso Online](https://1drv.ms/w/c/a0cd463b0888c876/IQDI3pB_cElHR4pPq7Z6g2hmAccUdfD-n2-_-tq0zxciGrM?e=ZuEcAc)) |
| 📊 **Apresentação Final** | [`docs/E6-entrega-final/`](./docs/E6-entrega-final/) |
| 🖥️ **Sistema (Ambiente de Homologação)** | Implantado via Render (substituir pelo link do Render se desejar exibir) |

---

## 🎯 Sobre o Projeto

* **Problema:** O controle de empréstimos de materiais na secretaria do IFPR-CRPG era realizado manualmente em registros físicos de papel, dificultando a rastreabilidade de itens emprestados, o controle de prazos de devolução e a emissão de relatórios gerenciais.
* **Solução:** O **SIGEO** é uma aplicação web responsiva que informatiza todo o ciclo operacional de empréstimos, oferecendo catálogo digital com busca e filtros, seleção de múltiplos itens, geração automática de códigos de retirada e devolução (QR Code e alfanumérico), leitura via câmera no balcão, notificações automáticas por e-mail, gestão de avarias/manutenção, bloqueio por inadimplência e relatórios gerenciais com gráficos e exportação em PDF/CSV.
* **Público-alvo:** Secretaria (Administradores e Atendentes), alunos e servidores (Solicitantes) do IFPR – Centro de Referência Ponta Grossa.
* **Tecnologias (Stack):** Python 3, Django (padrão MTV), PostgreSQL / SQLite, HTML5, CSS3, Bootstrap 5, JavaScript e Git/GitHub.

---

## 🗂️ Estrutura do Repositório

> **Nota arquitetural:** Seguindo o padrão oficial do *framework* Django e a configuração de *deploy*, o núcleo da aplicação (`manage.py`, `SIGEO/`, `templates/` e `static/`) encontra-se na raiz do repositório, separado dos diretórios de documentação e modelagem.

```text
.
├── README.md                  ← Identificação, arquitetura e instruções de execução
├── manage.py                  ← Gerenciador de comandos do Django
├── requirements.txt           ← Dependências do projeto Python
├── SIGEO/                     ← Configurações e aplicações principais do sistema
├── templates/                 ← Templates HTML das interfaces
├── static/                    ← Arquivos estáticos (CSS, JS e imagens da interface)
├── media/                     ← Imagens enviadas ao catálogo de objetos
├── diagramas/                 ← Arquivos .drawio e exportações PNG/SVG
├── prototipos/                ← Protótipos iniciais das interfaces
└── docs/                      ← Documentação acadêmica e entregas do projeto
    ├── E1-pre-projeto-corrigido/
    ├── aprovacao-e-termos-de-concordancia/
    ├── E2-introducao/
    ├── E3-fundamentacao-teorica/
    ├── E4-metodologia/
    ├── E5-desenvolvimento/
    └── E6-entrega-final/      ← Versão final (.docx, .pdf e apresentação)
