📖 Descrição

Este projeto tem como objetivo automatizar o envio de planilhas personalizadas de corrida diretamente para cada usuário via WhatsApp Web.
A solução foi desenvolvida em Python utilizando Selenium para interação com o navegador, com leitura e manipulação de dados em Excel através da biblioteca Pandas.

Com esse fluxo automatizado, elimina-se o envio manual, garantindo agilidade, precisão e escalabilidade no processo de distribuição das planilhas.

🎯 Funcionalidades

Leitura de dados dos alunos em planilha Excel.

Geração de arquivos de treino personalizados.

Abertura automática do WhatsApp Web.

Identificação do contato do aluno na lista.

Escrita e envio de mensagens personalizadas.

Anexo automático da planilha de corrida no chat.

🛠️ Tecnologias e Ferramentas

Python 3.x

Selenium (automação no WhatsApp Web)

Pandas (manipulação de dados)

OpenPyXL (leitura/escrita em Excel)

ChromeDriver (integração com Google Chrome)

Visual Studio Code

🚀 Como Executar o Projeto
1. Clonar o repositório
git clone https://github.com/seu-usuario/automacao-planilhas-corrida.git
cd automacao-planilhas-corrida

2. Criar e ativar ambiente virtual (opcional, mas recomendado)
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows

3. Instalar dependências
pip install -r requirements.txt

4. Configurar arquivos

Criar a pasta /planilhas e adicionar os arquivos Excel dos alunos.

Criar a pasta /output para salvar as planilhas geradas.

Atualizar o arquivo config.json com seletores do WhatsApp Web e caminho dos arquivos.

5. Executar a automação
python main.py

````📂 Estrutura do Projeto
📦 automacao-planilhas-corrida
 ┣ 📂 planilhas          # Planilhas de entrada (Excel)
 ┣ 📂 output             # Planilhas personalizadas geradas
 ┣ 📂 logs               # Logs de execução
 ┣ 📜 main.py            # Script principal
 ┣ 📜 config.json        # Configurações do sistema
 ┣ 📜 requirements.txt   # Dependências do projeto
 ┗ 📜 README.md          # Documentação
 ````

⚠️ Observações Importantes

O envio depende de o usuário estar logado no WhatsApp Web no navegador configurado.

É necessário manter o Google Chrome e o ChromeDriver atualizados.

Os seletores do WhatsApp Web podem mudar, exigindo ajustes no config.json.