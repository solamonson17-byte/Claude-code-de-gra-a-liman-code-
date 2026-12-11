# Liman AI Code — versão Windows

Aplicativo desktop que usa modelos de programação gratuitos executados localmente no próprio computador, por meio do Ollama.

## Modelos locais disponíveis
- **Qwen2.5-Coder 1.5B Instruct** — IA principal para criar e corrigir código.
- **DeepSeek-Coder 1.3B** — segunda IA para revisar a resposta da primeira.
- **CodeGemma 2B** — opção extra de programação (desativada inicialmente).
- **StarCoder2 3B** — opção extra de programação (desativada inicialmente).

Os modelos extras podem exigir mais memória. Baixe e ative somente um de cada vez se o computador ficar lento.

## Serviços online
ChatGPT, Gemini e Claude possuem sites próprios, mas o acesso gratuito pelo site não significa que exista uma API gratuita para conectar ao Liman. Nesta versão, eles não estão conectados automaticamente; o aplicativo usa os modelos locais do Ollama.

Os modelos são gratuitos para baixar e executar localmente. Não precisam de chave API nem de conta em serviços de IA. O desempenho depende do computador; modelos pequenos podem errar e responder mais devagar.

## Requisitos
- Windows 10 ou 11.
- Python 3.10 ou mais recente.
- Ollama instalado e aberto.
- Espaço em disco para baixar os modelos.

## Instalação
1. Instale o Ollama pelo site oficial: https://ollama.com/download/windows
2. Abra o CMD e baixe o modelo principal:
   `ollama pull qwen2.5-coder:1.5b-instruct`
3. Baixe o modelo revisor:
   `ollama pull deepseek-coder:1.3b`
4. (Opcional) Para baixar CodeGemma:
   `ollama pull codegemma:2b`
5. (Opcional) Para baixar StarCoder2:
   `ollama pull starcoder2:3b`
6. No GitHub, use **Code > Download ZIP** e extraia a pasta.
7. Abra o CMD dentro da pasta extraída.
8. Execute:
   `py -m pip install -r requirements.txt`
9. Inicie o programa:
   `py main.py`

## Como usar
1. Deixe o Ollama aberto em segundo plano.
2. Abra o Liman AI Code.
3. Na aba **Provedores de IA**, deixe Qwen e DeepSeek ativados.
4. Na aba **Projeto**, descreva o que deseja construir e clique em **Começar projeto**.
5. O Qwen gera a solução e o DeepSeek tenta revisar.

## Importante
- As IAs rodam localmente e não exigem assinatura ou chave API.
- O programa tenta o próximo modelo se o anterior falhar; isso não significa uso ilimitado.
- Com 8 GB de RAM, use os modelos pequenos indicados. A geração pode ser lenta porque o computador usa principalmente o processador.
- O aplicativo ainda mostra o código em texto; não cria automaticamente todos os arquivos do projeto nem executa testes.
- Não coloque senhas, chaves ou dados pessoais nos prompts.

## Próximas etapas
- Melhorar o editor e permitir salvar arquivos gerados.
- Adicionar testes e validação do código.
- Preparar instalador .exe.

## Créditos
Criador: **Solano Machado Monson**

## Aviso
O Liman AI Code ainda está em desenvolvimento e pode apresentar erros. Após alguns dias ou meses, serão lançadas atualizações para corrigir problemas e trazer versões melhores.
