# Como contribuir

> 🌎 **English speakers:** issues and pull requests in English are very welcome! Quick start: `python puxavideo.pyw` runs the app from source (Python standard library only, plus yt-dlp on PATH), and `build.ps1` builds the Windows `.exe`. Want PuxaVídeo in your language? All UI strings live in the `TEXTOS` object in `web/index.html`. Copy the `en` block, translate it, and open a PR.

Que bom que você quer ajudar! 🎉 Toda contribuição vale: relatar um bug, sugerir uma ideia, melhorar o texto ou mandar código.

## Relatar um problema

Abra uma [issue](https://github.com/nildotoni/puxavideo/issues/new/choose) e escolha **Bug**. Ajuda muito mandar:

- o link do vídeo (se for público);
- a mensagem de erro que apareceu no app;
- as últimas linhas do arquivo `puxavideo.log`, que fica na pasta do app.

> Antes de abrir: clique em **⟳ Atualizar yt-dlp** e tente de novo. Metade dos erros é yt-dlp desatualizado, porque os sites mudam toda semana.

Se o problema for do próprio yt-dlp (um site específico parou de funcionar até no terminal), o lugar certo é o [repositório do yt-dlp](https://github.com/yt-dlp/yt-dlp/issues).

## Rodar o projeto na sua máquina

Você precisa de Windows, Python 3.10+ e do yt-dlp:

```powershell
winget install Python.Python.3.13
winget install yt-dlp.yt-dlp
git clone https://github.com/nildotoni/puxavideo.git
cd puxavideo
python puxavideo.pyw
```

A página abre em `http://127.0.0.1:8765`. Para ver a tela com dados de exemplo, sem baixar nada, abra `http://127.0.0.1:8765/?demo`.

## Como o projeto é organizado

- `puxavideo.pyw`: servidor local (só biblioteca padrão do Python, sem dependências) que chama o `yt-dlp.exe` como processo.
- `web/index.html`: a página inteira (HTML, CSS e JS num arquivo só, sem build).
- `build.ps1`: gera o `.exe` com PyInstaller e copia yt-dlp e ffmpeg para `dist/PuxaVideo/bin`.

## Mandar um pull request

1. Faça um fork e crie um branch: `git checkout -b minha-melhoria`.
2. Mantenha o espírito do projeto: **simples, rápido de abrir, sem dependências extras**.
3. Teste baixando pelo menos um vídeo e, se mexeu no build, rode `build.ps1` e abra o `.exe`.
4. Escreva o commit e o PR explicando o porquê da mudança.

Os textos da interface ficam no objeto `TEXTOS` do `web/index.html` (português e inglês). Para adicionar um idioma, copie um dos blocos e traduza. O código está em português. Se preferir escrever o PR em inglês, tudo bem.

## Código de conduta

Ao participar, você concorda com o nosso [Código de Conduta](CODE_OF_CONDUCT.md). Resumindo: respeito sempre.
