"""ARA 198 — CLI e servidor local (127.0.0.1:1980)."""
import json
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .nucleo import TRILHAS, demo, grafico_svg, montar_plano
from .pagina import PAGINA

VERSAO = "1.0.0"
PORTA = 1980


def imprimir_demo():
    d = demo()
    p = d["plano_exemplo"]
    print("ARA 198 — Carreira em Tecnologia (demo determinística, 2026-12-16)")
    print("Trilhas:", ", ".join(v["nome"] for v in d["trilhas"].values()))
    print(f"\nPlano de exemplo: {p['nome_trilha']}, {p['horas_semana']} h/semana "
          f"({p['total_horas_12_semanas']} h em 12 semanas — {p['ritmo']})")
    for f in p["fases"]:
        print(f"  {f['fase']} ({f['horas']} h): {f['descricao']}")
    print(f"\nProntidão do portfólio: nota {p['prontidao']['nota']} — {p['prontidao']['faixa']}")
    print("Falta:", "; ".join(p["prontidao"]["faltando"]))
    print("Vagas-alvo:", ", ".join(p["vagas_alvo"]))
    print("\nRessalva:", d["ressalva"])


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def _json(self, obj, status=200):
        corpo = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def do_GET(self):
        if self.path == "/api/health":
            self._json({"ok": True, "agente": "ara198", "porta": PORTA})
        elif self.path == "/api/demo":
            self._json(demo())
        elif self.path in ("/", "/index.html"):
            corpo = PAGINA.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(corpo)))
            self.end_headers()
            self.wfile.write(corpo)
        else:
            self._json({"erro": "não encontrado"}, 404)

    def do_POST(self):
        if self.path != "/api/plano":
            return self._json({"erro": "não encontrado"}, 404)
        try:
            dados = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
            plano = montar_plano(dados.get("trilha", "desenvolvimento"),
                                 int(dados.get("horas_semana", 10)),
                                 int(dados.get("nivel", 0)),
                                 [bool(x) for x in dados.get("marcados", [])] or None)
            self._json(plano)
        except (ValueError, TypeError) as e:
            self._json({"erro": str(e)}, 400)


def criar_servidor(porta=PORTA):
    return ThreadingHTTPServer(("127.0.0.1", porta), Handler)


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    cmd = argv[0] if argv else "demo"
    if cmd in ("--version", "version"):
        print("ara198", VERSAO)
    elif cmd == "demo":
        imprimir_demo()
    elif cmd == "plano":
        if len(argv) < 2:
            print("uso: ara198 plano exemplo/plano.json", file=sys.stderr)
            return 2
        with open(argv[1], encoding="utf-8") as f:
            dados = json.load(f)
        plano = montar_plano(dados.get("trilha", "desenvolvimento"),
                             int(dados.get("horas_semana", 10)),
                             int(dados.get("nivel", 0)),
                             [bool(x) for x in dados.get("marcados", [])] or None)
        print(json.dumps(plano, ensure_ascii=False, indent=2))
    elif cmd == "grafico":
        dest = argv[1] if len(argv) > 1 else "assets/grafico.svg"
        with open(dest, "w", encoding="utf-8") as f:
            f.write(grafico_svg())
        print("grafico escrito em", dest)
    elif cmd == "serve":
        print(f"ARA 198 em http://127.0.0.1:{PORTA} (só nesta máquina)")
        criar_servidor().serve_forever()
    else:
        print("comandos: demo | plano <arquivo.json> | grafico [destino] | serve | --version", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
