# SIGEO — Sistema de Gerenciamento de Empréstimos de Objetos

Sistema web responsivo desenvolvido para centralizar, automatizar e rastrear o gerenciamento de empréstimos e devoluções de objetos e equipamentos institucionais do **IFPR – Centro de Referência Ponta Grossa**. O sistema conta com validação via QR Code, notificações automáticas por e-mail e geração de relatórios gerenciais.

**Disciplina:** Projeto e Desenvolvimento de Sistemas (PDS) · IFPR – Centro de Referência Ponta Grossa · 2026  
**Curso:** Técnico em Informática Integrado ao Ensino Médio  
**Orientador:** Prof. Dr. João Henrique Berssanette (`@Profe-Berssa-IFPR`)

---

## 👥 Equipe

| Nome | GitHub | Função no Projeto |
| :--- | :--- | :--- |
| **Bruna Vitória de Melo Delgobo** | [@brunavdelgobo](https://github.com/brunavdelgobo) | Back-end / Diagramação |
| **Eloah Spinelli** | [@eloah-spinafre](https://github.com/eloah-spinafre) | Banco de dados / Documentação |
| **Lucky Tobias** | [@luckzilla](https://github.com/luckzilla) | Front-end / Documentação |

---

## 🔗 Links do Projeto

| Recurso | Acesso / Localização |
| :--- | :--- |
| 🌐 **Sistema publicado (Homologação)** | [https://sigeo.onrender.com](https://sigeo.onrender.com) |
| 📄 **Documentação Final (.docx e .pdf)** | [`docs/E6-entrega-final/`](./docs/E6-entrega-final/) |
| 📊 **Apresentação Final (Slides)** | [`docs/E6-entrega-final/`](./docs/E6-entrega-final/) |
| 💻 **Repositório GitHub** | [2026-pds-sigeo](https://github.com/brunavdelgobo/2026-pds-sigeo) |

> **Observação:** O sistema está hospedado no Render, em uma instância gratuita. Após um período de inatividade, o primeiro acesso pode levar aproximadamente 50 segundos para inicialização.

---

## 🎯 Sobre o Projeto

**Problema:** O controle de empréstimos de materiais na secretaria do IFPR – Centro de Referência Ponta Grossa era realizado manualmente, por meio de registros físicos em papel. Esse processo dificultava a rastreabilidade dos itens emprestados, o acompanhamento dos prazos de devolução e a emissão de relatórios gerenciais.

**Solução:** O SIGEO informatiza o ciclo operacional de empréstimos e devoluções, oferecendo um catálogo digital, gerenciamento de solicitações, geração de códigos exclusivos para retirada e devolução, validação por QR Code e notificações automáticas por e-mail.

**Público-alvo:** Secretaria (administradores e atendentes), alunos e servidores (solicitantes) do IFPR – Centro de Referência Ponta Grossa.

### Funcionalidades Principais

- **Autenticação e perfis:** Cadastro de usuários com matrícula e e-mail institucional, login, edição de perfil e controle de permissões.
- **Catálogo e solicitações:** Visualização do acervo de objetos disponíveis, busca, filtros, seleção de múltiplos itens e acompanhamento dos pedidos.
- **Retirada e devolução via QR Code:** Geração de códigos exclusivos para cada operação e leitura por meio da câmera do dispositivo.
- **Notificações por e-mail:** Envio automático de comprovantes e avisos relacionados aos empréstimos e às devoluções.
- **Gestão administrativa:** Cadastro de objetos, acompanhamento de empréstimos ativos, gerenciamento de avarias e manutenção e controle de inadimplência.
- **Relatórios gerenciais:** Geração e exportação de relatórios nos formatos PDF e CSV.
- **Avaliação:** Formulário de feedback preenchido no momento da devolução dos objetos.

---

## 🛠️ Tecnologias Utilizadas

| Categoria | Tecnologias |
| :--- | :--- |
| **Back-end** | Python 3.14, Django 6.1.1 e Gunicorn |
| **Banco de Dados** | PostgreSQL (Neon), `dj-database-url` e `psycopg2-binary` |
| **Armazenamento de arquivos** | Cloudinary e `django-cloudinary-storage` |
| **Front-end** | HTML5, CSS3, Bootstrap 5 e JavaScript |
| **Geração de QR Code** | `qrcode` |
| **Geração e manipulação de documentos** | `xhtml2pdf`, `reportlab`, `pypdf` e `Pillow` |
| **Configuração de ambiente** | `python-dotenv` |

---

## 🗂️ Estrutura do Repositório

Seguindo a estrutura padrão do framework Django, o núcleo da aplicação encontra-se na raiz do repositório, separado dos diretórios de documentação e modelagem.

```text
.
├── README.md                  # Identificação e instruções do projeto
├── manage.py                  # Gerenciador de comandos do Django
├── requirements.txt           # Dependências do projeto
├── SIGEO/                     # Configurações e aplicações principais
├── templates/                 # Templates HTML das interfaces
├── static/                    # CSS, JavaScript e imagens
├── media/                     # Arquivos de mídia locais
├── diagramas/                 # Diagramas Draw.io e exportações
├── prototipos/                # Protótipos das interfaces
└── docs/                      # Documentação acadêmica
    ├── E1-pre-projeto-corrigido/
    ├── aprovacao-e-termos-de-concordancia/
    ├── E2-introducao/
    ├── E3-fundamentacao-teorica/
    ├── E4-metodologia/
    ├── E5-desenvolvimento/
    └── E6-entrega-final/      # Documentos finais e apresentação
```

---

## 🚀 Como Acessar o Sistema

O SIGEO está disponível publicamente para testes e avaliação por meio do Render.

**Acesse:** https://sigeo.onrender.com

Não é necessário instalar Python, baixar o código-fonte ou configurar um banco de dados para utilizar a versão publicada.

---

## 💻 Como Instalar e Executar Localmente

Para executar o SIGEO em um computador local, siga as instruções abaixo.

### Pré-requisitos

Antes de iniciar, é necessário possuir:

- Python 3.14 instalado;
- Git instalado;
- Acesso a um banco de dados PostgreSQL;
- Conta no Cloudinary para armazenamento de imagens e arquivos;
- Conta Gmail com Senha de App configurada, caso deseje utilizar o envio de e-mails.

**Importante:** A execução local independente requer a configuração de credenciais próprias para os serviços externos utilizados pelo projeto. Não disponibilize senhas, chaves de API ou arquivos `.env` no repositório público.

### 1. Clonar o repositório

Abra o terminal e execute:

```bash
git clone https://github.com/brunavdelgobo/2026-pds-sigeo.git
cd 2026-pds-sigeo
```

### 2. Criar e ativar o ambiente virtual

O ambiente virtual permite instalar as dependências do projeto sem interferir em outras instalações Python do computador.

**Windows (PowerShell):**

```bash
python -m venv venv
venv\Scripts\Activate.ps1
```

**Windows (CMD):**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar as dependências

Com o ambiente virtual ativado, execute:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Esse comando instala as bibliotecas necessárias para o funcionamento da aplicação, conforme especificado no arquivo `requirements.txt`.

### 4. Configurar as variáveis de ambiente

Na raiz do projeto, na mesma pasta do arquivo `manage.py`, crie um arquivo chamado `.env`.

Preencha-o com as credenciais dos serviços utilizados pelo projeto:

```env
SECRET_KEY=sua-chave-secreta-do-django
DEBUG=True
DATABASE_URL=postgresql://usuario:senha@host:5432/banco?sslmode=require

CLOUDINARY_CLOUD_NAME=seu_cloud_name
CLOUDINARY_API_KEY=sua_api_key
CLOUDINARY_API_SECRET=sua_api_secret

EMAIL_HOST_USER=seu-email@gmail.com
EMAIL_HOST_PASSWORD=sua-senha-de-app-do-gmail
```

**Atenção:**

- Os valores apresentados são exemplos e devem ser substituídos pelas credenciais próprias de quem estiver executando o projeto.
- O banco PostgreSQL deverá estar criado e acessível por meio da URL de conexão configurada.
- Para o envio de e-mails pelo Gmail, utilize uma Senha de App, e não a senha normal da conta.
- Os nomes das variáveis devem corresponder exatamente aos utilizados nas configurações do projeto (`SIGEO/settings.py`).
- O arquivo `.env` contém informações confidenciais e não deve ser enviado ao GitHub.

### 5. Aplicar as migrações do banco de dados

Com o banco de dados configurado, execute:

```bash
python manage.py migrate
```

Esse comando cria e atualiza as tabelas necessárias para o funcionamento do sistema.

### 6. Criar um superusuário

Para acessar o painel administrativo e realizar o gerenciamento inicial do sistema, execute:

```bash
python manage.py createsuperuser
```

Em seguida, informe os dados solicitados pelo Django, como nome de usuário, e-mail e senha.

### 7. Iniciar o servidor local

Para iniciar a aplicação, execute:

```bash
python manage.py runserver
```

Após a inicialização, acesse pelo navegador:

| Recurso | Endereço local |
| :--- | :--- |
| **Sistema SIGEO** | http://127.0.0.1:8000/ |
| **Painel Administrativo** | http://127.0.0.1:8000/admin/ |

---

## ☁️ Configuração de Deploy (Render)

O projeto utiliza o Render para hospedagem da aplicação web.

Para publicar uma nova instância, configure no painel do serviço as variáveis de ambiente necessárias ao funcionamento do sistema, utilizando credenciais próprias.

**Build Command:**

```bash
pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate
```

**Start Command:**

```bash
gunicorn SIGEO.wsgi:application
```

O serviço também deve possuir um banco PostgreSQL acessível e as configurações de ambiente compatíveis com o projeto.

---

## 📦 Status das Entregas

As etapas e os documentos acadêmicos do projeto estão organizados no diretório `docs/` do repositório.

| Entrega | Descrição | Status |
| :--- | :--- | :--- |
| **E1** | Pré-projeto corrigido | Disponível no repositório |
| **Aprovação e termos** | Documentos de concordância | Disponível no repositório |
| **E2** | Introdução | Disponível no repositório |
| **E3** | Fundamentação teórica | Disponível no repositório |
| **E4** | Metodologia | Disponível no repositório |
| **E5** | Desenvolvimento | Disponível no repositório |
| **E6** | Documentação final e apresentação | Disponível no repositório |
| **Sistema Web** | Aplicação hospedada no Render | Publicado para testes e homologação |

---

## 🔒 Segurança

Para preservar a segurança das informações e das integrações do sistema:

- Credenciais e chaves de API devem ser armazenadas em variáveis de ambiente.
- O arquivo `.env` não deve ser versionado ou disponibilizado publicamente.
- O arquivo `.gitignore` deve conter a entrada `.env`.
- Senhas de contas pessoais e credenciais de serviços externos não devem ser inseridas diretamente no código-fonte.
- Cada pessoa que executar o projeto localmente deverá configurar suas próprias credenciais.

---

**SIGEO — Sistema de Gerenciamento de Empréstimos de Objetos**  
Projeto desenvolvido no âmbito da disciplina de Projeto e Desenvolvimento de Sistemas (PDS) — IFPR, Centro de Referência Ponta Grossa, 2026.
