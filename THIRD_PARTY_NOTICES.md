# Componentes de terceiros

O código do PuxaVídeo está sob a licença MIT (veja [LICENSE](LICENSE)). O `.exe` distribuído nos [Releases](https://github.com/nildotoni/puxavideo/releases) leva junto, na pasta `bin`, programas de outros projetos. Cada um tem a própria licença:

| Programa | Licença | Código-fonte |
|---|---|---|
| **yt-dlp** (`bin/yt-dlp.exe`) | [The Unlicense](https://github.com/yt-dlp/yt-dlp/blob/master/LICENSE) (domínio público) | https://github.com/yt-dlp/yt-dlp |
| **FFmpeg** (`bin/ffmpeg.exe`, `bin/ffprobe.exe`) | [GPL v3](https://www.gnu.org/licenses/gpl-3.0.html) (build "gpl" do yt-dlp/FFmpeg-Builds) | https://github.com/yt-dlp/FFmpeg-Builds e https://ffmpeg.org/download.html |
| **Python** (embutido no `PuxaVideo.exe` pelo PyInstaller) | [PSF License](https://docs.python.org/3/license.html) | https://www.python.org |
| **PyInstaller** (bootloader) | [GPL v2 com exceção de bootloader](https://github.com/pyinstaller/pyinstaller/blob/develop/COPYING.txt) | https://github.com/pyinstaller/pyinstaller |

O PuxaVídeo não altera esses programas. Ele só os executa como processos separados.

O FFmpeg é software livre sob GPL. Você pode obter o código-fonte exato da build usada nos links acima. Se precisar de ajuda para isso, abra uma issue.

FFmpeg é uma marca registrada de Fabrice Bellard. O PuxaVídeo não tem relação com os projetos FFmpeg ou yt-dlp.
