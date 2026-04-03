# Antes de usar
Primeiro certifique-se que você tem as ferramentas necessárias para rodar a script sem problemas.
1. [Baixar e instalar o Python 3.10](https://www.python.org/downloads/release/python-3100/)

2. [Baixar e instalar o ADB](https://developer.android.com/tools/releases/platform-tools?hl=pt-br)

3. Instale as dependências do projeto com o `PIP`
```cmd
pip install colorama
```

# Como usar

1. Ative o `MODO DESENVOLVEDOR` no dispositivo.

2. Ative a `DEPURAÇÃO USB` nas opções do desenvolvedor.

3. Execute a script e espere aparecer `[ESPERANDO]`

4. Conecte o dispositivo com o computador via cabo.

5. Aguarde aparecer uma modal pedindo permissão para autorizar o computador e toque para permitir.

# Lista branca
O arquivo de texto `listabranca.txt` contém uma lista de aplicativos linha por linha que a script vai ignorar por padrão, nela você quer listar aplicativos popularmente confiáveis, você pode customiza-lá de acordo com seu uso.