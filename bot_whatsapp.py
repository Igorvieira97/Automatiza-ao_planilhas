import os
import sys
import time
import urllib.parse
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

# Detecta se está rodando como .exe (PyInstaller) ou como .py
if getattr(sys, 'frozen', False):
    # Quando está no .exe, arquivos estão dentro de sys._MEIPASS
    base_dir = sys._MEIPASS
else:
    # Quando está no .py, usa o diretório do script
    base_dir = os.path.dirname(os.path.abspath(__file__))

# Defina pasta fixa para o perfil do Chrome (fora do bundle)
caminho_perfil = os.path.join(os.path.expanduser("~"), "whatsapp_profile")

# Caminhos dos arquivos e pastas
caminho_driver = os.path.join(base_dir, "chromedriver.exe")
caminho_pdfs = os.path.join(base_dir, "pdfs")
caminho_planilha_alunos = os.path.join(base_dir, "alunos", "alunos.csv")

# Configurando o navegador com o perfil fixo
chrome_options = Options()
chrome_options.add_argument(f"user-data-dir={caminho_perfil}")
chrome_options.add_argument("--start-maximized")

# Instancia o navegador
servico = Service(executable_path=caminho_driver)
navegador = webdriver.Chrome(service=servico, options=chrome_options)

# Abre o WhatsApp Web
navegador.get("https://web.whatsapp.com")

# 🕑 AGUARDA WHATSAPP CARREGAR
print("⏳ Aguardando carregar o WhatsApp Web...")
while len(navegador.find_elements(By.ID, "side")) < 1:
    time.sleep(6)
print("✅ WhatsApp Web carregado!")

# 📊 LÊ A PLANILHA DE ALUNOS
alunos_df = pd.read_csv(caminho_planilha_alunos)

# 📤 ENVIO DAS MENSAGENS E PDFs
for _, row in alunos_df.iterrows():
    nome = row['nome']
    telefone = str(row['telefone'])
    numero_limpo = ''.join(filter(str.isdigit, telefone))

    # 🔍 ENCONTRA O PDF MAIS RECENTE
    arquivos_aluno = [f for f in os.listdir(caminho_pdfs) if f.startswith(nome) and f.endswith(".pdf")]
    if not arquivos_aluno:
        print(f"❌ Nenhum PDF encontrado para {nome}")
        continue

    pdf_mais_recente = max(arquivos_aluno, key=lambda f: os.path.getctime(os.path.join(caminho_pdfs, f)))
    caminho_pdf = os.path.abspath(os.path.join(caminho_pdfs, pdf_mais_recente))

    # 📝 MENSAGEM TEXTO
    mensagem = urllib.parse.quote(f"Olá {nome}, segue sua planilha da semana 🏃💨")
    link_mensagem = f"https://web.whatsapp.com/send?phone={numero_limpo}&text={mensagem}"
    navegador.get(link_mensagem)

    # ⏱️ Espera o chat carregar
    time.sleep(10)

    # 📩 CLICA NO BOTÃO DE ENVIAR MENSAGEM
    try:
        botao_enviar_msg = navegador.find_element(By.CSS_SELECTOR, "button[aria-label='Enviar']")
        botao_enviar_msg.click()
        print(f"✉️ Mensagem enviada para {nome}")
    except:
        print(f"⚠️ Não consegui enviar mensagem para {nome}")
        continue

    # 📎 CLICA NO CLIPE DE ANEXAR
    time.sleep(5)
    try:
        botao_clipe = navegador.find_element(By.CSS_SELECTOR, "button[title='Anexar']")
        botao_clipe.click()
        time.sleep(2)

        input_file = navegador.find_element(By.XPATH, "//input[@accept='*']")
        input_file.send_keys(caminho_pdf)
        time.sleep(4)

        botao_enviar_pdf = navegador.find_element(
            By.XPATH,
            "//div[@role='button' and @aria-label='Enviar' and contains(@class, 'x1pse0pq')]"
        )
        botao_enviar_pdf.click()

        print(f"✅ PDF enviado para {nome}: {pdf_mais_recente}")
    except Exception as e:
        print(f"❌ Erro ao enviar PDF para {nome}: {e}")

    time.sleep(5)

# 🚪 Finaliza
print("✅ Processo finalizado.")
navegador.quit()
