<div align="center">

🇧🇷 [Português](README.md) · 🌎 **English**

<img src="assets/puxavideo.ico" width="96" alt="PuxaVídeo icon">

# PuxaVídeo

**Paste the link. Click Download. Done.**

Download videos from TikTok, Instagram, YouTube, X, Facebook and [over a thousand other sites](https://github.com/yt-dlp/yt-dlp/blob/master/supportedsites.md), with no watermark, no ads and no sketchy websites in the middle.

[![Download for Windows](https://img.shields.io/badge/Download_for_Windows-PuxaVideo.zip-ff3d6e?style=for-the-badge&logo=windows&logoColor=white)](https://github.com/nildotoni/puxavideo/releases/latest/download/PuxaVideo-windows-x64.zip)

[![Release](https://img.shields.io/github/v/release/nildotoni/puxavideo?label=release&color=ff8a3d)](https://github.com/nildotoni/puxavideo/releases)
[![Downloads](https://img.shields.io/github/downloads/nildotoni/puxavideo/total?label=downloads&color=3ccf8e)](https://github.com/nildotoni/puxavideo/releases)
[![MIT License](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![Windows 10/11](https://img.shields.io/badge/Windows-10%20%7C%2011-0078D6?logo=windows)](#)
[![GitHub Sponsors](https://img.shields.io/badge/sponsor-GitHub-EA4AAA?logo=githubsponsors&logoColor=white)](https://github.com/sponsors/nildotoni)

<img src="docs/screenshot.png" width="720" alt="PuxaVídeo window: a box to paste the link, MP4 video and MP3 audio buttons, and the download list with a progress bar">

</div>

> *"Puxa vídeo"* is Brazilian Portuguese for *"grab the video"*. 🇧🇷 The app is made in Brazil, so its interface is in Portuguese for now. It has only a handful of buttons, though, and the [cheat sheet below](#-button-cheat-sheet) covers all of them. An English interface is on the roadmap, and contributions are welcome!

## ✨ Why use it

- **Opens instantly:** double-click and it's open in your browser in about a second.
- **Nothing to install:** the `.exe` ships with everything inside (yt-dlp and ffmpeg).
- **Private:** runs 100% on your computer. No third-party website sees what you download.
- **No watermark** on TikTok, and the best quality available.
- **MP4 video or MP3 audio only.**
- **Batch downloads:** paste a list of links, one per line.
- **Reels and login-only videos:** uses your browser's login (Chrome, Edge, Firefox, Brave, Opera, Opera GX).
- **Keeps working:** a button updates yt-dlp whenever a site changes.

## 🚀 Get started in 1 minute

1. **[Download PuxaVideo-windows-x64.zip](https://github.com/nildotoni/puxavideo/releases/latest/download/PuxaVideo-windows-x64.zip)**.
2. Extract the folder anywhere (for example `Documents\PuxaVideo`).
3. Open **`PuxaVideo.exe`**.
4. Paste the link and click **Baixar** (Download). Files are saved to `Downloads\PuxaVideo`.

<details>
<summary><b>Windows says "Windows protected your PC"?</b></summary>

This shows up for any new program without a paid code-signing certificate. Click **More info** → **Run anyway**. The code is fully open in this repository, and the `.exe` is built by [build.ps1](build.ps1).

</details>

## 🔤 Button cheat sheet

| On screen | Meaning |
|---|---|
| **Cole o link aqui** | Paste the link here (one per line for several) |
| **📋 Colar** | Paste from clipboard |
| **🎬 Vídeo MP4** / **🎵 Só áudio MP3** | Video (MP4) / Audio only (MP3) |
| **Baixar** | Download (or press `Ctrl+Enter`) |
| **Usar login do navegador** | Use your browser's login (for reels and private videos) |
| **⟳ Atualizar yt-dlp** | Update yt-dlp (try this first if a site stops working) |
| **Salvando em** · **Trocar** · **Abrir pasta** | Saving to · Change folder · Open folder |
| **Mostrar na pasta** | Show the file in Explorer |
| **Cancelar** · **Tentar de novo** | Cancel · Try again |
| **Fechar navegador e tentar de novo** | Close the browser and retry (when it's locking its cookies) |
| **Limpar concluídos** · **Fechar app** | Clear finished · Quit the app |
| **pronto** · **na fila** · **erro** | done · queued · error |

## 📸 Instagram and login-only videos

1. Under **Usar login do navegador**, pick the browser where you're logged in.
2. Click **Baixar**.
3. If you see a message that the browser is locking its cookies, click **Fechar navegador e tentar de novo**. Chrome, Edge and Opera lock their login file while they're open. Reopen your browser afterwards and restore your tabs.

Your cookies are read only at download time and sent only to the video's own site. PuxaVídeo never stores or sends them anywhere else.

## ❓ FAQ

<details>
<summary><b>A site that used to work stopped downloading</b></summary>

Click **⟳ Atualizar yt-dlp**. Sites change often, and yt-dlp ships fixes almost every week.
</details>

<details>
<summary><b>Why does it open in the browser?</b></summary>

It keeps the app light and instant to open. The page runs only on your PC (`127.0.0.1`), not over the internet. The app quits by itself about 2 minutes after you close the tab, or right away with **Fechar app**.
</details>

<details>
<summary><b>Why is it so big? (about 140 MB zipped, 320 MB extracted)</b></summary>

Almost all of it is **ffmpeg**, which merges video with audio and converts to MP3. It's bundled so you don't have to install anything.
</details>

<details>
<summary><b>Mac or Linux?</b></summary>

The `.exe` is Windows-only. The code (`puxavideo.pyw`) is plain Python and should run elsewhere with yt-dlp installed, but it hasn't been tested yet. PRs are welcome!
</details>

## 🛠️ For developers

```powershell
winget install Python.Python.3.13
winget install yt-dlp.yt-dlp
git clone https://github.com/nildotoni/puxavideo.git
cd puxavideo
python puxavideo.pyw                                     # run from source
powershell -ExecutionPolicy Bypass -File build.ps1        # build dist\PuxaVideo\PuxaVideo.exe
```

The backend is Python's standard library only, and the UI is one HTML file. Open `http://127.0.0.1:8765/?demo` to see the UI with sample data. See [CONTRIBUTING.md](CONTRIBUTING.md) (in Portuguese). **Issues and pull requests in English are very welcome.**

## ☕ Buy me a coffee?

PuxaVídeo is free, ad-free, and will stay that way. If it saved you a video and you'd like to say thanks, a one-time coffee makes my day. No subscription, no strings attached:

[![Sponsor on GitHub](https://img.shields.io/badge/Buy_me_a_coffee-GitHub_Sponsors-EA4AAA?style=for-the-badge&logo=githubsponsors&logoColor=white)](https://github.com/sponsors/nildotoni)

Can't donate? A ⭐ **star** on GitHub helps other people find the project, and that means a lot too.

## ⚖️ Responsible use

Use PuxaVídeo to download content you own, content in the public domain, or content you have permission to save. Respect creators' copyrights and each site's terms of service. This project is not affiliated with TikTok, Instagram, YouTube or any other platform.

## 🙏 Credits

The heavy lifting is done by [yt-dlp](https://github.com/yt-dlp/yt-dlp) and [FFmpeg](https://ffmpeg.org). PuxaVídeo is just a friendly face on top of them. Third-party licenses are listed in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

Code released under the [MIT](LICENSE) license.
