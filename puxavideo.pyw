"""PuxaVídeo — baixa vídeos do TikTok, Instagram, YouTube e outros sites.

Abre uma página no navegador (http://127.0.0.1:8765) e usa o yt-dlp por baixo.
Rode com pythonw para não abrir janela preta:  pythonw puxavideo.pyw
"""

import json
import os
import shutil
import socket
import subprocess
import sys
import threading
import time
import uuid
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

PORTA = 8765
ENDERECO = f"http://127.0.0.1:{PORTA}"
CONGELADO = getattr(sys, "frozen", False)  # True quando roda como PuxaVideo.exe
# Arquivos do app (página, ícone): dentro do .exe ou ao lado do script.
PASTA_APP = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
# Configuração e log: ao lado do .exe (ou do script).
PASTA_DADOS = Path(sys.executable).resolve().parent if CONGELADO else PASTA_APP
ARQ_CONFIG = PASTA_DADOS / "config.json"
ARQ_LOG = PASTA_DADOS / "puxavideo.log"
PAGINA = PASTA_APP / "web" / "index.html"
APPDATA = os.environ.get("APPDATA", "")
LOCALAPPDATA = os.environ.get("LOCALAPPDATA", "")

# Navegadores para "Usar login do navegador": nome no yt-dlp e processo (para fechar antes de ler os cookies).
NAVEGADORES = {
    "chrome": {"yt": "chrome", "exe": "chrome.exe", "nome": "Chrome"},
    "edge": {"yt": "edge", "exe": "msedge.exe", "nome": "Edge"},
    "firefox": {"yt": "firefox", "exe": "firefox.exe", "nome": "Firefox"},
    "brave": {"yt": "brave", "exe": "brave.exe", "nome": "Brave"},
    "opera": {"yt": "opera", "exe": "opera.exe", "nome": "Opera"},
    "operagx": {"yt": f"opera:{APPDATA}\\Opera Software\\Opera GX Stable", "exe": "opera.exe", "nome": "Opera GX"},
}
SEM_JANELA = 0x08000000 if os.name == "nt" else 0  # CREATE_NO_WINDOW
TEMPO_OCIOSO = 120  # segundos sem a página aberta (e sem downloads) para o app fechar sozinho

PADRAO = {
    "pasta": str(Path.home() / "Downloads" / "PuxaVideo"),
    "modo": "video",       # video | audio
    "cookies": "",         # "", chrome, edge, firefox, brave, opera
}

trava = threading.Lock()
limite = threading.Semaphore(3)  # até 3 downloads ao mesmo tempo
tarefas: dict[str, dict] = {}
ultimo_ping = time.time()


def log(msg: str) -> None:
    try:
        with open(ARQ_LOG, "a", encoding="utf-8") as f:
            f.write(time.strftime("%Y-%m-%d %H:%M:%S ") + msg + "\n")
    except OSError:
        pass


def ler_config() -> dict:
    cfg = dict(PADRAO)
    try:
        cfg.update(json.loads(ARQ_CONFIG.read_text(encoding="utf-8")))
    except (OSError, ValueError):
        pass
    return cfg


def salvar_config(cfg: dict) -> None:
    ARQ_CONFIG.write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")


PASTA_BIN = PASTA_DADOS / "bin"  # yt-dlp.exe e ffmpeg.exe que vêm junto com o app


def comando_ytdlp() -> list[str] | None:
    embutido = PASTA_BIN / "yt-dlp.exe"
    if embutido.is_file():
        return [str(embutido)]
    exe = shutil.which("yt-dlp")
    if exe:
        return [exe]
    if CONGELADO:
        return None
    try:
        import yt_dlp  # noqa: F401
        return [sys.executable.replace("pythonw", "python"), "-m", "yt_dlp"]
    except ImportError:
        return None


def montar_args(url: str, modo: str, pasta: str, cookies: str) -> list[str]:
    args = [
        "--newline", "--progress", "--no-playlist", "--windows-filenames",
        "--encoding", "utf-8", "--no-colors", "--no-update",
        "-P", pasta,
        "-o", "%(uploader,channel,id)s - %(title).70B [%(id)s].%(ext)s",
        "--print", "video:TITULO:%(title)s",
        "--print", "after_move:ARQUIVO:%(filepath)s",
        "--progress-template",
        "download:PROG:%(progress._percent_str)s|%(progress._speed_str)s|%(progress._eta_str)s",
    ]
    if modo == "audio":
        args += ["-x", "--audio-format", "mp3", "--audio-quality", "0"]
    else:
        args += ["-f", "bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4]/bv*+ba/b",
                 "--merge-output-format", "mp4"]
    if (PASTA_BIN / "ffmpeg.exe").is_file():
        args += ["--ffmpeg-location", str(PASTA_BIN)]
    if cookies:
        args += ["--cookies-from-browser", NAVEGADORES.get(cookies, {}).get("yt", cookies)]
    return args + ["--", url]


def atualizar(tid: str, **campos) -> None:
    with trava:
        tarefas[tid].update(campos)


def executar(tid: str) -> None:
    with limite:
        t = tarefas[tid]
        if t["status"] == "cancelado":
            return
        base = comando_ytdlp()
        if not base:
            atualizar(tid, status="erro", erro="yt-dlp não encontrado. Rode: winget install yt-dlp.yt-dlp")
            return
        Path(t["pasta"]).mkdir(parents=True, exist_ok=True)
        cmd = base + montar_args(t["url"], t["modo"], t["pasta"], t["cookies"])
        atualizar(tid, status="baixando")
        log("INICIO " + t["url"])
        ultimas: list[str] = []
        try:
            proc = subprocess.Popen(
                cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                encoding="utf-8", errors="replace", creationflags=SEM_JANELA,
            )
            atualizar(tid, pid=proc.pid)
            for linha in proc.stdout:
                linha = linha.strip()
                if not linha:
                    continue
                if linha.startswith("PROG:"):
                    pct, vel, eta = (linha[5:].split("|") + ["", "", ""])[:3]
                    try:
                        num = float(pct.strip().rstrip("%"))
                    except ValueError:
                        num = None
                    atualizar(tid, pct=num, vel=vel.strip(), eta=eta.strip())
                elif linha.startswith("TITULO:"):
                    atualizar(tid, titulo=linha[7:])
                elif linha.startswith("ARQUIVO:"):
                    with trava:
                        tarefas[tid]["arquivos"].append(linha[8:])
                else:
                    ultimas = (ultimas + [linha])[-8:]
            proc.wait()
        except Exception as e:  # noqa: BLE001
            atualizar(tid, status="erro", erro=str(e))
            log(f"ERRO {t['url']}: {e}")
            return

        if tarefas[tid].get("status") == "cancelado":
            return
        if proc.returncode == 0 and tarefas[tid]["arquivos"]:
            atualizar(tid, status="pronto", pct=100.0)
            log("OK " + " | ".join(tarefas[tid]["arquivos"]))
        else:
            erro = next((l for l in reversed(ultimas) if "ERROR" in l), ultimas[-1] if ultimas else "falhou")
            atualizar(tid, status="erro", erro=traduzir_erro(erro))
            log(f"ERRO {t['url']}: " + " / ".join(ultimas))


def traduzir_erro(erro: str) -> str:
    e = erro.lower()
    if "could not copy" in e and "cookie" in e:
        return ("TRAVADO: o navegador está aberto (ou rodando perto do relógio) e travou os cookies. "
                "Feche o navegador e tente de novo, ou use o botão 'Fechar navegador e tentar de novo'.")
    if "could not find" in e and "cookie" in e:
        return "Não achei os cookies desse navegador. Confira se escolheu o navegador certo."
    if "login" in e or "cookies" in e or "rate-limit" in e or "private" in e:
        return ("O site pediu login. Escolha em 'Usar login do navegador' o navegador em que você "
                "está logado (Opera GX, Chrome...) e tente de novo.")
    if "unsupported url" in e:
        return "Esse link não é de um site suportado ou não é de um vídeo."
    if "unable to download" in e or "http error" in e:
        return "Não consegui acessar o vídeo. Pode ser link errado, vídeo apagado ou yt-dlp desatualizado. Detalhe: " + erro
    return erro.replace("ERROR: ", "")


def nova_tarefa(url: str, cfg: dict) -> str:
    tid = uuid.uuid4().hex[:8]
    with trava:
        tarefas[tid] = {
            "id": tid, "url": url, "modo": cfg["modo"], "pasta": cfg["pasta"],
            "cookies": cfg["cookies"], "status": "na fila", "pct": None, "vel": "",
            "eta": "", "titulo": "", "arquivos": [], "erro": "", "criado": time.time(),
        }
    threading.Thread(target=executar, args=(tid,), daemon=True).start()
    return tid


def abrir_no_explorer(caminho: str) -> None:
    p = Path(caminho)
    if p.is_file():
        subprocess.Popen(["explorer", "/select,", str(p)])
    else:
        p.mkdir(parents=True, exist_ok=True)
        os.startfile(str(p))


def escolher_pasta(atual: str) -> str:
    """Abre a janela do Windows para escolher pasta (via PowerShell, funciona no script e no .exe)."""
    ps = (
        "[Console]::OutputEncoding=[Text.Encoding]::UTF8;"
        "Add-Type -AssemblyName System.Windows.Forms;"
        "$f=New-Object System.Windows.Forms.Form -Property @{TopMost=$true};"
        "$d=New-Object System.Windows.Forms.FolderBrowserDialog;"
        "$d.Description='Onde salvar os vídeos?';$d.SelectedPath=$env:PV_ATUAL;"
        "if($d.ShowDialog($f) -eq 'OK'){$d.SelectedPath}"
    )
    out = subprocess.run(
        ["powershell", "-NoProfile", "-STA", "-Command", ps], capture_output=True, text=True,
        encoding="utf-8", errors="replace", creationflags=SEM_JANELA, env={**os.environ, "PV_ATUAL": atual},
    )
    return out.stdout.strip()


def fechar_navegador(chave: str) -> bool:
    nav = NAVEGADORES.get(chave)
    if not nav:
        return False
    subprocess.run(["taskkill", "/F", "/IM", nav["exe"]], capture_output=True, creationflags=SEM_JANELA)
    time.sleep(1.5)  # dá tempo de o Windows soltar o arquivo de cookies
    return True


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a):  # silencia o log padrão
        pass

    def responder(self, dados, codigo=200, tipo="application/json; charset=utf-8"):
        corpo = dados if isinstance(dados, bytes) else json.dumps(dados, ensure_ascii=False).encode()
        self.send_response(codigo)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(corpo)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(corpo)

    def corpo_json(self) -> dict:
        n = int(self.headers.get("Content-Length") or 0)
        try:
            return json.loads(self.rfile.read(n) or b"{}")
        except ValueError:
            return {}

    def do_GET(self):
        global ultimo_ping
        self.path = self.path.split("?", 1)[0]
        if self.path in ("/", "/index.html"):
            ultimo_ping = time.time()
            self.responder(PAGINA.read_bytes(), tipo="text/html; charset=utf-8")
        elif self.path == "/icone.ico":
            self.responder((PASTA_APP / "assets" / "puxavideo.ico").read_bytes(), tipo="image/x-icon")
        elif self.path == "/api/estado":
            ultimo_ping = time.time()
            with trava:
                lista = sorted(tarefas.values(), key=lambda t: t["criado"], reverse=True)
                lista = [{k: v for k, v in t.items() if k != "pid"} for t in lista]
            self.responder({"config": ler_config(), "tarefas": lista,
                            "ytdlp": comando_ytdlp() is not None})
        else:
            self.responder({"erro": "não encontrado"}, 404)

    def do_POST(self):
        # Só aceita pedidos vindos da própria página (evita outro site mandar comandos).
        origem = self.headers.get("Origin", "")
        if origem and origem != ENDERECO:
            return self.responder({"erro": "origem bloqueada"}, 403)
        dados = self.corpo_json()
        cfg = ler_config()

        if self.path == "/api/baixar":
            for chave in ("modo", "cookies"):
                if chave in dados:
                    cfg[chave] = dados[chave]
            salvar_config(cfg)
            urls = [u.strip() for u in str(dados.get("urls", "")).split() if u.strip().startswith("http")]
            if not urls:
                return self.responder({"erro": "Cole pelo menos um link começando com http."}, 400)
            ids = [nova_tarefa(u, cfg) for u in urls]
            self.responder({"ids": ids})

        elif self.path == "/api/abrir":
            tid = dados.get("id")
            with trava:
                t = tarefas.get(tid) if tid else None
            alvo = (t["arquivos"][-1] if t and t["arquivos"] else (t["pasta"] if t else cfg["pasta"]))
            abrir_no_explorer(alvo)
            self.responder({"ok": True})

        elif self.path == "/api/pasta":
            nova = escolher_pasta(cfg["pasta"])
            if nova:
                cfg["pasta"] = str(Path(nova))
                salvar_config(cfg)
            self.responder({"pasta": cfg["pasta"]})

        elif self.path == "/api/cancelar":
            with trava:
                t = tarefas.get(dados.get("id"))
                pid = t.get("pid") if t else None
                if t and t["status"] in ("na fila", "baixando"):
                    t["status"] = "cancelado"
            if pid:
                subprocess.run(["taskkill", "/PID", str(pid), "/T", "/F"],
                               capture_output=True, creationflags=SEM_JANELA)
            self.responder({"ok": True})

        elif self.path == "/api/fechar-e-repetir":
            # Só roda quando a pessoa clica no botão da tarefa que falhou por cookies travados.
            with trava:
                t = tarefas.get(dados.get("id"))
            if not t or not t["cookies"]:
                return self.responder({"erro": "Tarefa sem navegador escolhido."}, 400)
            fechar_navegador(t["cookies"])
            cfg["cookies"] = t["cookies"]
            self.responder({"ids": [nova_tarefa(t["url"], {**cfg, "modo": t["modo"]})]})

        elif self.path == "/api/atualizar":
            base = comando_ytdlp()
            if not base:
                return self.responder({"erro": "yt-dlp não encontrado."}, 400)
            out = subprocess.run(base + ["-U"], capture_output=True, text=True, encoding="utf-8",
                                 errors="replace", creationflags=SEM_JANELA, timeout=180)
            texto = (out.stdout + out.stderr).strip().splitlines()
            log("ATUALIZAR: " + " / ".join(texto))
            self.responder({"msg": texto[-1] if texto else "ok"})

        elif self.path == "/api/limpar":
            with trava:
                for tid in [k for k, v in tarefas.items() if v["status"] not in ("na fila", "baixando")]:
                    del tarefas[tid]
            self.responder({"ok": True})

        elif self.path == "/api/sair":
            self.responder({"ok": True})
            threading.Thread(target=lambda: (time.sleep(0.3), os._exit(0)), daemon=True).start()

        else:
            self.responder({"erro": "não encontrado"}, 404)


def ja_rodando() -> bool:
    with socket.socket() as s:
        s.settimeout(0.5)
        return s.connect_ex(("127.0.0.1", PORTA)) == 0


def vigia_ocioso() -> None:
    """Fecha o app sozinho quando a página foi fechada e não há download em andamento."""
    while True:
        time.sleep(15)
        with trava:
            ocupado = any(t["status"] in ("na fila", "baixando") for t in tarefas.values())
        if not ocupado and time.time() - ultimo_ping > TEMPO_OCIOSO:
            log("Fechando por inatividade")
            os._exit(0)


def main() -> None:
    if ja_rodando():  # já aberto: só mostra a página de novo
        webbrowser.open(ENDERECO)
        return
    servidor = ThreadingHTTPServer(("127.0.0.1", PORTA), Handler)
    threading.Thread(target=vigia_ocioso, daemon=True).start()
    if "--sem-navegador" not in sys.argv:
        threading.Timer(0.4, lambda: webbrowser.open(ENDERECO)).start()
    log("Aberto em " + ENDERECO)
    servidor.serve_forever()


if __name__ == "__main__":
    main()
