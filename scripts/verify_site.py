"""Verificación de N12: axe (WCAG 2.2 AA + buenas prácticas) en EN y ES, claro y oscuro; móvil 390 px sin scroll
horizontal; el estimador usado de verdad (se cambian respuestas y se compara con Python); cifras de P13 en la cabecera;
documentos servidos. Salida: verificacion/sitio.json y verificacion/resultados.json"""
import functools
import json
import re
import subprocess
import sys
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from soc2.estimador import estimar  # noqa: E402

TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "best-practice"]
PAGINAS = ("/soc2-readiness/", "/es/preparacion-soc2/")
PUERTO = 4635
LAB = json.loads((ROOT / "datos" / "pp13-laboratorio.json").read_text(encoding="utf-8"))


class Q(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def guess_type(self, path):
        return "text/javascript" if str(path).endswith(".js") else super().guess_type(path)


def main():
    s = ThreadingHTTPServer(("127.0.0.1", PUERTO), functools.partial(Q, directory=str(ROOT / "site")))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{PUERTO}"
    out = {"axe": {}}
    axe = Axe()
    shots = ROOT / "docs" / "capturas"
    shots.mkdir(parents=True, exist_ok=True)
    errores = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        for scheme in ("light", "dark"):
            ctx = b.new_context(color_scheme=scheme, viewport={"width": 1280, "height": 900})
            pg = ctx.new_page()
            for path in PAGINAS:
                pg.goto(base + path)
                pg.evaluate("document.querySelectorAll('details').forEach(d => d.open = true)")
                v = axe.run(pg, options={"runOnly": {"type": "tag", "values": TAGS}}).response["violations"]
                out["axe"][f"{path} {scheme}"] = [{"id": x["id"], "n": len(x["nodes"]), "target": x["nodes"][0]["target"]} for x in v]
            pg.goto(base + PAGINAS[1])
            pg.screenshot(path=str(shots / f"pagina-{'oscuro' if scheme == 'dark' else 'claro'}.png"), full_page=(scheme == "light"))
            if scheme == "light":
                pg.screenshot(path=str(ROOT / "web" / "og.png"), clip={"x": 0, "y": 0, "width": 1200, "height": 630})
            ctx.close()
        ctx = b.new_context(viewport={"width": 1280, "height": 900})
        pg = ctx.new_page()
        pg.on("pageerror", lambda e: errores.append(str(e)))
        pg.on("console", lambda m: errores.append(m.text) if m.type == "error" else None)
        pg.goto(base + PAGINAS[0])
        leer = lambda: {k: pg.inner_text(f"#e-{k}") for k in ("total", "costo", "tarifa", "semanas")} | {"meses_deshabilitado": pg.is_disabled("#f-meses")}  # noqa: E731
        inicial = leer()
        pg.fill("#f-cuentas", "2")
        pg.fill("#f-controles", "18")
        pg.select_option("#f-iac", "si")
        pg.select_option("#f-tipo", "II")
        pg.fill("#f-meses", "6")
        pg.fill("#f-tarifa", "38")
        final = leer()
        esperado = estimar(cuentas=2, regiones=2, controles_fallando=18, iac=True, tipo="II", meses=6, tarifa=38)
        esperado_ini = estimar(cuentas=1, regiones=2, controles_fallando=15, iac=False, tipo="I", meses=6, tarifa=35)
        pg.fill("#f-tarifa", "12")
        tarifa_baja = pg.inner_text("#e-tarifa")
        pg.fill("#f-tarifa", "38")
        pg.locator("#estimar").scroll_into_view_if_needed()
        pg.screenshot(path=str(shots / "estimador.png"))
        metricas = pg.locator(".hallmark .met dd").all_inner_texts()
        archivos = {}
        for f in ("/docs/ACUERDO-SUBCONTRATACION.md", "/docs/DIAGNOSTICO-BRECHAS.md", "/docs/PLAN-PROYECTO.md", "/docs/PROGRAMAS-PARTNERS.md"):
            r = pg.request.get(base + f)
            archivos[f] = r.status == 200 and len(r.body()) > 500
        enlace_p13 = pg.locator('a[href^="https://pp13-evidencias-soc2-aws"]').count()
        ctx.close()
        m = b.new_context(viewport={"width": 390, "height": 844}, color_scheme="dark")
        pg = m.new_page()
        for path in PAGINAS:
            pg.goto(base + path)
            out[f"movil_sin_scroll_horizontal {path}"] = pg.evaluate("document.documentElement.scrollWidth <= innerWidth")
        pg.goto(base + PAGINAS[1])
        pg.screenshot(path=str(shots / "movil-oscuro.png"))
        b.close()
    s.shutdown()
    out.update({"estimador": {"inicial": inicial, "final": final, "esperado": esperado, "tarifa_12_se_ajusta_a": tarifa_baja}, "metricas_cabecera": metricas, "archivos": archivos, "errores_js": errores})
    out["axe_total"] = sum(sum(x["n"] for x in v) for v in out["axe"].values())
    (ROOT / "verificacion").mkdir(exist_ok=True)
    (ROOT / "verificacion" / "sitio.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

    pruebas = subprocess.run([sys.executable, "-X", "utf8", "-m", "unittest", "discover", "-s", "tests", "-t", "."], cwd=ROOT, capture_output=True, text=True)
    n = re.search(r"Ran (\d+) tests", pruebas.stderr)
    dig = lambda x: int(re.sub(r"\D", "", x) or 0)  # noqa: E731
    res = {"fecha": "2026-12-02", "estimador_caso": {"pedido": "2 cuentas, 2 regiones, 18 controles fallando, con IaC, Type II 6 meses, US$38/h", "pagina": final, "python": esperado},
           "metricas_cabecera_p13": metricas, "axe_violaciones_total": out["axe_total"], "paginas_x_modos": len(out["axe"]), "errores_js": len(errores),
           "movil_sin_scroll_horizontal": all(v for k, v in out.items() if k.startswith("movil_")),
           "pruebas": {"ejecutadas": int(n.group(1)) if n else 0, "ok": pruebas.returncode == 0, "saltadas": pruebas.stderr.count("skipped")}}
    res["criterios"] = {
        "estimador_igual_que_python": dig(final["total"]) == esperado["total_horas"] and dig(final["costo"]) == esperado["costo"] and dig(final["tarifa"]) == esperado["tarifa"],
        "estimador_inicial_igual_que_python": dig(inicial["total"]) == esperado_ini["total_horas"] and inicial["meses_deshabilitado"],
        "tarifa_minima_25_respetada": dig(tarifa_baja) == 25,
        "cabecera_con_cifras_reales_de_p13": metricas[0] == str(LAB["controles_comprobados"]) and metricas[1] == f'{LAB["sembrados_detectados"]}/{LAB["sembrados_total"]}',
        "enlace_al_caso_p13": enlace_p13 >= 1, "documentos_servidos": all(archivos.values()),
        "axe_0": out["axe_total"] == 0, "movil_ok": res["movil_sin_scroll_horizontal"], "sin_errores_js": not errores, "pruebas_ok": res["pruebas"]["ok"],
    }
    (ROOT / "verificacion" / "resultados.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(res, ensure_ascii=False, indent=1))
    print(json.dumps(out["axe"], ensure_ascii=False))
    if pruebas.returncode:
        print(pruebas.stderr[-3000:])


if __name__ == "__main__":
    main()
