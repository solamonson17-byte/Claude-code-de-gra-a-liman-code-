# Liman AI Code — Android

Aplicativo Android beta, separado da versão Windows.

## Recursos implementados
- Menu principal preto e roxo.
- Tela **Criar projeto**, que envia uma descrição para o modelo principal configurado.
- Tela **Revisar código**, que envia o código para o modelo revisor configurado.
- Histórico local das respostas (até 30 entradas).
- Configurações de endereço HTTPS, nome do modelo e chave opcional para cada serviço.
- Tela de atualizações com acesso à página Releases do GitHub.

## Como conectar as IAs
O app Android precisa de um serviço online compatível com a API de chat OpenAI (`/v1/chat/completions`). Configure os endereços e nomes dos modelos em **Configurações**. A chave de acesso, quando necessária, fica apenas na memória durante a sessão e precisa ser digitada novamente quando o app for fechado.

A versão Windows usa Ollama no próprio computador. O Android não consegue usar esse Ollama quando o computador está desligado. Os sites gratuitos de ChatGPT, Gemini e Claude não fornecem automaticamente uma API gratuita para este app. Não há serviço de IA online incluído ou uso ilimitado garantido.

## Gerar o APK pelo GitHub
O workflow `.github/workflows/android-apk.yml` compila automaticamente um APK de depuração quando há alterações na pasta Android ou quando iniciado manualmente.

1. Abra a aba **Actions** deste repositório.
2. Selecione **Build Android APK**.
3. Aguarde o processo terminar com sucesso.
4. Abra a execução concluída e procure **Artifacts**.
5. Baixe `Liman-AI-Code-Android-debug` e extraia o ZIP.
6. No Android, abra o arquivo `app-debug.apk` para instalar. O Android poderá pedir autorização para instalar arquivos dessa origem.

Se o workflow falhar, abra a execução no GitHub e consulte os logs. O APK só estará disponível depois de uma compilação concluída com sucesso.

## Importante
- Esta é uma versão beta; teste antes de distribuir.
- O APK de depuração é para testes, não é uma versão assinada para publicação na Play Store.
- Não compartilhe chaves de API. Não coloque senhas ou dados pessoais nos prompts.
- A versão Windows permanece na raiz do repositório e não é substituída.

Criador: **Solano Machado Monson**
