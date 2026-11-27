<div align="center">

🇧🇷 **Português** · 🌎 [English](README.en.md)

<img src="assets/puxavideo.ico" width="96" alt="Ícone do PuxaVídeo">

# PuxaVídeo

**Cole o link. Clique em Baixar. Pronto.**

Baixe vídeos do TikTok, Instagram, YouTube, X, Facebook e de [mais de mil sites](https://github.com/yt-dlp/yt-dlp/blob/master/supportedsites.md), sem marca d'água, sem anúncios e sem mandar nada para sites estranhos.

[![Baixar para Windows](https://img.shields.io/badge/Baixar_para_Windows-PuxaVideo.zip-ff3d6e?style=for-the-badge&logo=windows&logoColor=white)](https://github.com/nildotoni/puxavideo/releases/latest/download/PuxaVideo-windows-x64.zip)

[![Versão](https://img.shields.io/github/v/release/nildotoni/puxavideo?label=vers%C3%A3o&color=ff8a3d)](https://github.com/nildotoni/puxavideo/releases)
[![Downloads](https://img.shields.io/github/downloads/nildotoni/puxavideo/total?label=downloads&color=3ccf8e)](https://github.com/nildotoni/puxavideo/releases)
[![Licença MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-blue)](LICENSE)
[![Windows 10/11](https://img.shields.io/badge/Windows-10%20%7C%2011-0078D6?logo=windows)](#)
[![Apoie via PIX](https://img.shields.io/badge/apoie-PIX-32BCAD?logo=pix&logoColor=white)](https://livepix.gg/nilderas)
[![GitHub Sponsors](https://img.shields.io/badge/sponsor-GitHub-EA4AAA?logo=githubsponsors&logoColor=white)](https://github.com/sponsors/nildotoni)

<img src="docs/screenshot.png" width="720" alt="Tela do PuxaVídeo: caixa para colar o link, botões Vídeo MP4 e Só áudio MP3, e a lista de downloads com barra de progresso">

</div>

## ✨ Por que usar

- **Rápido de abrir:** dois cliques no atalho e ele abre no navegador em 1 segundo.
- **Nada para instalar:** o `.exe` já vem com tudo dentro (yt-dlp e ffmpeg).
- **Privado:** roda 100% no seu computador. Nenhum site intermediário vê o que você baixa.
- **Sem marca d'água** no TikTok, e na melhor qualidade disponível.
- **Vídeo MP4 ou só o áudio em MP3.**
- **Vários de uma vez:** cole uma lista de links, um por linha.
- **Reels e vídeos que pedem login:** usa o login do seu navegador (Chrome, Edge, Firefox, Brave, Opera, Opera GX).
- **Em português e inglês:** segue o idioma do Windows, e o botão 🌎 troca quando você quiser.
- **Sempre funcionando:** botão para atualizar o yt-dlp quando algum site mudar.

## 🚀 Começando em 1 minuto

1. **[Baixe o PuxaVideo-windows-x64.zip](https://github.com/nildotoni/puxavideo/releases/latest/download/PuxaVideo-windows-x64.zip)**.
2. Extraia a pasta onde quiser (por exemplo, `Documentos\PuxaVideo`).
3. Abra o **`PuxaVideo.exe`**.
4. Cole o link e clique em **Baixar**. Os arquivos vão para `Downloads\PuxaVideo`.

> **Atalho na Área de Trabalho:** clique com o botão direito no `PuxaVideo.exe` → *Mostrar mais opções* → *Enviar para* → *Área de trabalho (criar atalho)*.

<details>
<summary><b>O Windows mostrou "O Windows protegeu o computador"?</b></summary>

Isso aparece com todo programa novo que não tem assinatura digital paga. Clique em **Mais informações** → **Executar assim mesmo**. O código é aberto e está todo aqui no repositório, e o `.exe` é gerado pelo [build.ps1](build.ps1).

</details>

## 📸 Instagram e vídeos que pedem login

1. Em **Usar login do navegador**, escolha o navegador em que você está logado no Instagram.
2. Clique em **Baixar**.
3. Se aparecer o aviso de que o navegador está travando os cookies, clique em **Fechar navegador e tentar de novo**. O Chrome, o Edge e o Opera travam o arquivo de login enquanto estão abertos. Depois é só abrir o navegador de novo e restaurar as abas.

Seus cookies são lidos só na hora do download e enviados apenas ao site do vídeo. O PuxaVídeo não guarda nem envia seus cookies para nenhum outro lugar.

## ❓ Perguntas frequentes

<details>
<summary><b>Parou de baixar de um site que funcionava</b></summary>

Clique em **⟳ Atualizar yt-dlp**. Os sites mudam com frequência e o yt-dlp é atualizado quase toda semana para acompanhar.
</details>

<details>
<summary><b>Onde ficam os vídeos? Dá para mudar?</b></summary>

Por padrão em `Downloads\PuxaVideo`. Clique em **Trocar** para escolher outra pasta, ou em **Mostrar na pasta** para abrir o Explorer no arquivo.
</details>

<details>
<summary><b>Por que ele abre no navegador?</b></summary>

Assim a interface fica leve, bonita e abre instantaneamente. Ela funciona só no seu PC (`127.0.0.1`), sem internet no meio. O app fecha sozinho uns 2 minutos depois que você fecha a aba, ou na hora pelo botão **Fechar app**.
</details>

<details>
<summary><b>Por que é tão grande? (zip de cerca de 140 MB, pasta de cerca de 320 MB)</b></summary>

Quase tudo é o **ffmpeg**, que junta o vídeo com o áudio e converte para MP3. Ele vai incluído para você não precisar instalar nada.
</details>

<details>
<summary><b>Funciona no Mac ou no Linux?</b></summary>

O `.exe` é só para Windows. O código (`puxavideo.pyw`) é Python puro e deve rodar em outros sistemas com o yt-dlp instalado, mas ainda não foi testado. Contribuições são bem-vindas!
</details>

## 🛠️ Para desenvolvedores

```powershell
winget install Python.Python.3.13
winget install yt-dlp.yt-dlp
git clone https://github.com/nildotoni/puxavideo.git
cd puxavideo
python puxavideo.pyw                                   # roda pelo código
powershell -ExecutionPolicy Bypass -File build.ps1      # gera dist\PuxaVideo\PuxaVideo.exe
powershell -ExecutionPolicy Bypass -File criar_atalho.ps1  # atalhos na Área de Trabalho e no Menu Iniciar
```

| Arquivo | Para que serve |
|---|---|
| `puxavideo.pyw` | Servidor local que controla o yt-dlp (só biblioteca padrão do Python) |
| `web/index.html` | A interface inteira, num arquivo só (abra `/?demo` para ver com dados de exemplo) |
| `build.ps1` | Gera o `.exe` com PyInstaller e embute yt-dlp e ffmpeg em `bin/` |
| `criar_atalho.ps1` | Cria os atalhos (usa o `.exe` se ele existir) |
| `ferramentas/gerar_icone.py` | Desenha o ícone em Python puro |

Quer ajudar? Leia o [guia de contribuição](CONTRIBUTING.md). Ideias e bugs vão nas [issues](https://github.com/nildotoni/puxavideo/issues).

## ☕ Me paga um cafezinho?

O PuxaVídeo é gratuito, sem anúncios, e vai continuar assim. Se ele te salvou algum vídeo e você quiser agradecer, um cafezinho já deixa o dia mais feliz. É uma doação única, sem assinatura e sem compromisso:

| 🇧🇷 No Brasil | 🌎 From abroad |
|:---:|:---:|
| [![Apoie via PIX](https://img.shields.io/badge/Apoie_via_PIX-LivePix-32BCAD?style=for-the-badge&logo=pix&logoColor=white)](https://livepix.gg/nilderas) | [![Sponsor on GitHub](https://img.shields.io/badge/Sponsor-GitHub-EA4AAA?style=for-the-badge&logo=githubsponsors&logoColor=white)](https://github.com/sponsors/nildotoni) |
| PIX, qualquer valor | Buy me a coffee, one-time · credit card, any country |

Qualquer valor ajuda, e doar é totalmente opcional. Outras formas de apoiar, que também valem muito:

- ⭐ **Dê uma estrela** aqui no GitHub. Isso ajuda outras pessoas a encontrarem o projeto.
- 📣 **Compartilhe** com quem vive pedindo "como baixa esse vídeo?".
- 🐞 **Relate bugs** e sugira ideias nas [issues](https://github.com/nildotoni/puxavideo/issues).

## ⚖️ Uso responsável

Use o PuxaVídeo para baixar conteúdo que é seu, que está em domínio público ou que você tem permissão para salvar. Respeite os direitos autorais dos criadores e os termos de uso de cada site. O projeto não tem relação com o TikTok, o Instagram, o YouTube ou outras plataformas.

## 🙏 Créditos

O trabalho pesado é feito pelo [yt-dlp](https://github.com/yt-dlp/yt-dlp) e pelo [FFmpeg](https://ffmpeg.org). O PuxaVídeo é só uma interface amigável em cima deles. As licenças desses componentes estão em [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

Código sob a licença [MIT](LICENSE).
