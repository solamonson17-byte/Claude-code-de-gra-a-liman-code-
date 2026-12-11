# Liman AI Code — versão Windows

Primeiro protótipo desktop para coordenar diferentes provedores de IA compatíveis com a API da OpenAI.

## O que já existe
- Interface desktop em Python/Tkinter.
- Configuração de vários provedores e modelos.
- Tentativa automática do próximo provedor quando o anterior falha.
- Uma segunda IA pode revisar a solução.
- Chaves guardadas no Gerenciador de Credenciais do Windows (via keyring), não no GitHub.
- Área de resultado para copiar o código.

## Requisitos
- Windows 10 ou 11.
- Python 3.10 ou mais recente.
- Acesso às APIs dos provedores que você decidir conectar.

## Como iniciar
1. Instale Python e marque a opção Add Python to PATH.
2. No GitHub, use Code > Download ZIP e extraia a pasta.
3. Abra o terminal dentro da pasta extraída.
4. Execute:

   py -m pip install -r requirements.txt
   py main.py

5. Abra Provedores de IA, configure nome, URL da API, modelo e chave.
6. Marque Ativar e clique Salvar provedores.
7. Volte à aba Projeto e descreva o que deseja construir.

## Importante
- O aplicativo não fornece tokens nem contorna limites. A troca automática apenas tenta outro provedor configurado quando uma chamada falha.
- Nem todo serviço oferece API gratuita. Confira cotas, preços e regras de cada serviço.
- Nunca publique chaves de API no GitHub nem envie suas chaves pelo chat.
- A revisão é uma análise textual; não substitui executar testes.
- Este protótipo ainda não cria arquivos de projeto automaticamente nem executa código gerado.

## Próximas etapas
- Melhorar o editor e permitir salvar arquivos gerados.
- Adicionar testes e validação do código.
- Adicionar conectores específicos e tratamento de limites por provedor.
- Preparar instalador .exe.
