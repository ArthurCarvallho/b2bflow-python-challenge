import os
import requests
from dotenv import load_dotenv
from supabase import create_client, Client

def main():
    print("[LOG] Iniciando o sistema de disparos...")
    
    load_dotenv()

    # Puxa as credenciais do .env 
    SUPABASE_URL = os.getenv("SUPABASE_URL")
    SUPABASE_KEY = os.getenv("SUPABASE_KEY")
    ZAPI_INSTANCE = os.getenv("ZAPI_INSTANCE")
    ZAPI_TOKEN = os.getenv("ZAPI_TOKEN") 
    ZAPI_CLIENT_TOKEN = os.getenv("ZAPI_CLIENT_TOKEN") 

    if not all([SUPABASE_URL, SUPABASE_KEY, ZAPI_INSTANCE, ZAPI_TOKEN, ZAPI_CLIENT_TOKEN]):
        print("[CRÍTICO] Faltam variáveis no arquivo .env! Adicione o ZAPI_CLIENT_TOKEN.")
        return

    # 2. CONEXÃO COM O BANCO DE DADOS (SUPABASE)
    try:
        print("[LOG] Conectando ao banco de dados Supabase...")
        supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
        
        resposta = supabase.table("CONTATOS").select("*").limit(3).execute()
        contatos = resposta.data

        if not contatos:
            print("[ALERTA] Nenhum contato encontrado na tabela do Supabase.")
            return

        print(f"[LOG] Encontrados {len(contatos)} contatos. Iniciando disparos...")

    except Exception as erro_banco:
        print(f"[CRÍTICO] Falha ao conectar ou ler o banco de dados: {erro_banco}")
        return

    # 3. ORQUESTRAÇÃO DE DISPAROS (Z-API)
    
    url_zapi = f"https://api.z-api.io/instances/{ZAPI_INSTANCE}/token/{ZAPI_TOKEN}/send-text"
    
    for contato in contatos:
        nome = contato.get("nome") or contato.get("Nome")
        telefone = contato.get("telefone") or contato.get("Telefone")

        if not nome or not telefone:
            print(f"[ALERTA] Contato ignorado por falta de dados: {contato}")
            continue 

        mensagem = f"Olá, {nome} tudo bem com você?"
        
        payload = {
            "phone": telefone,
            "message": mensagem
        }

       
        headers = {
            'Client-Token': ZAPI_CLIENT_TOKEN,
            'Content-Type': 'application/json'
        }
   
        # 4. REQUISIÇÃO HTTP
        try:
            print(f"[LOG] Enviando mensagem para {nome} ({telefone})...")
           
            response = requests.post(url_zapi, json=payload, headers=headers)      
           
            if response.status_code in [200, 201]:
                print(f"[SUCESSO] Mensagem entregue para {nome}.")
            else:
                print(f"[ERRO DE API] Código {response.status_code}.")
                
        except requests.exceptions.RequestException as erro_api:
            print(f"[CRÍTICO] Falha na conexão: {erro_api}")

    print("[LOG] Processo finalizado.")

if __name__ == "__main__":
    main()