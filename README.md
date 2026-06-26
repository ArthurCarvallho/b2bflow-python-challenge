```markdown
# Sistema de disparo em python 

Este repositório contém a solução do desafio técnico para a vaga de Estágio em Desenvolvimento Python na b2bflow. O sistema é um script de automação que consome dados de um banco no Supabase e realiza disparos de mensagens no WhatsApp através da Z-API.

## Tecnologias Utilizadas
- **Python 3.x**
- **Supabase** (Banco de dados na nuvem)
- **Z-API** (Gateway de envio de WhatsApp)
- **Requests** (Requisições HTTP)
- **Python-dotenv** (Segurança e blindagem de credenciais)

##  Setup da Tabela (Supabase)
Para que o sistema funcione corretamente, certifique-se de criar uma tabela no seu projeto Supabase com a seguinte estrutura:

- **Nome da Tabela:** `CONTATOS`
- **Colunas:**
  - `id` (Gerado automaticamente)
  - `nome` (Tipo: *text*)
  - `telefone` (Tipo: *text* - Formato exigido: DDI + DDD + Número, ex: `5534999999999`)

##  Variáveis de Ambiente (.env)
Seguindo as boas práticas de segurança, as chaves de API não devem ser comitadas. Crie um arquivo chamado exatamente `.env` na pasta raiz do projeto e preencha com as suas credenciais:

```env
SUPABASE_URL=seu_url_aqui
SUPABASE_KEY=sua_chave_anon_public_aqui
ZAPI_INSTANCE=seu_id_de_instancia_aqui
ZAPI_TOKEN=seu_token_aqui
ZAPI_CLIENT_TOKEN=seu_client_token_de_seguranca_aqui
```

##  Como Rodar o Projeto

Siga o passo a passo abaixo para rodar a aplicação localmente:

1. **Clone o repositório:**
```bash
git clone https://github.com/ArthurCarvallho/b2bflow-python-challenge.git
cd b2bflow-python-challenge

```


2. **Crie e ative um ambiente virtual (Opcional, mas recomendado):**
```bash
# No Windows
python -m venv venv
venv\Scripts\activate

# No Linux/Mac
python3 -m venv venv
source venv/bin/activate

```


3. **Instale as dependências:**
```bash
pip install -r requirements.txt

```


4. **Execute o script:**
```bash
python app.py

```



Ao executar, o terminal exibirá logs detalhados (Trilha de Execução) mostrando a conexão com o banco e o status do envio (Sucesso ou Erro) para cada contato processado.

---

