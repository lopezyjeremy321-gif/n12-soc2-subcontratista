"""Pruebas de N12: contraste, estimador JS = Python, reglas de tarifa ($25–40/h) y horas, cifras de P13 iguales a su
resultado real, mensaje solo para firmas (sin venta directa ni título «vCISO» para Jeremy), palabras prohibidas y datos privados."""
import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path

from soc2 import estimador as K
from soc2.estimador import estimar

ROOT = Path(__file__).resolve().parent.parent
LAB = json.loads((ROOT / "datos" / "pp13-laboratorio.json").read_text(encoding="utf-8"))
P13_VIVO = ROOT.parent / "pp13-evidencias-soc2-aws" / "verificacion" / "laboratorio.json"


def _lum(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


PARES = {"texto": ("#1f1a1c", "#fbf8f4"), "apagado": ("#5a5157", "#ffffff"), "apagado crema": ("#5a5157", "#fbf8f4"), "enlace": ("#7a2e52", "#fbf8f4"), "enlace tarjeta": ("#7a2e52", "#ffffff"),
         "ok": ("#1e6a45", "#fbf8f4"), "peligro": ("#a3261d", "#fbf8f4"), "héroe": ("#f7efe6", "#2b1d2f"), "héroe apagado": ("#d9c9cf", "#2b1d2f"), "acento": ("#f0a35e", "#2b1d2f"),
         "columna texto": ("#f7efe6", "#3a2840"), "columna acento": ("#f0a35e", "#3a2840"), "botón": ("#2b1d2f", "#f0a35e"),
         "oscuro texto": ("#f2ecef", "#141014"), "oscuro tarjeta": ("#f2ecef", "#1d181e"), "oscuro apagado": ("#cbbfc6", "#1d181e"), "oscuro enlace": ("#f0a8c8", "#141014"),
         "oscuro enlace tarjeta": ("#f0a8c8", "#1d181e"), "oscuro ok": ("#8be0b0", "#141014"), "oscuro peligro": ("#ff9e95", "#141014"), "oscuro héroe": ("#f7efe6", "#1c1220"),
         "oscuro acento": ("#f0a35e", "#1c1220"), "oscuro héroe apagado": ("#d9c9cf", "#1c1220")}
PROHIBIDAS = re.compile(r"\b(certificad[oa]s?|garantizad[oa]s?|certified|guaranteed)\b", re.I)
PRIVADOS = ("luisfeliz073", "lopezyjeremy321@gmail")


class Contraste(unittest.TestCase):
    def test_tokens(self):
        malos = {k: round(ratio(a, b), 2) for k, (a, b) in PARES.items() if ratio(a, b) < 4.5}
        self.assertFalse(malos, malos)


class Estimador(unittest.TestCase):
    CASOS = [(1, 1, 15, False, "I", 0, 35), (1, 2, 15, False, "II", 6, 35), (3, 2, 20, True, "II", 12, 40), (1, 1, 0, True, "I", 0, 25), (10, 4, 25, False, "II", 3, 30),
             (0, 0, -5, False, "II", 1, 10), (20, 9, 99, True, "II", 50, 99), ("", "x", "", False, "I", "", ""), (2, 1, 7, False, "I", 0, 33.9)]

    def test_js_igual_que_python(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("node no instalado")
        k = {x: getattr(K, x) for x in ("TARIFA_MIN", "TARIFA_MAX", "TARIFA_DEFECTO", "HORAS_SEMANA", "DIAG_BASE", "DIAG_CUENTA", "DIAG_REGION", "REMED_POR_CONTROL_MEDIAS", "EVID_BASE", "EVID_CUENTA", "POLITICAS", "OBS_POR_MES")}
        js = (f"const N=require({json.dumps(str(ROOT / 'web' / 'estimador.js'))});const k={json.dumps(k)};"
              f"console.log(JSON.stringify({json.dumps(self.CASOS)}.map(a=>N.estimar(k,...a))))")
        out = json.loads(subprocess.run([node, "-e", js], capture_output=True, text=True, check=True).stdout)
        self.assertEqual(out, [estimar(*c) for c in self.CASOS])

    def test_reglas(self):
        r = estimar()
        self.assertEqual(r["horas"], {"diagnostico": 6, "remediacion": 29, "evidencias": 4, "politicas": 6, "observacion": 0})
        self.assertEqual((r["total_horas"], r["costo"], r["semanas_proyecto"]), (45, 1575, 3))
        self.assertEqual(estimar(tarifa=10)["tarifa"], 25)          # nunca por debajo de lo acordado en la lista auditada
        self.assertEqual(estimar(tarifa=99)["tarifa"], 40)
        self.assertEqual(estimar(tipo="II", meses=6)["horas"]["observacion"], 18)
        self.assertLess(estimar(iac=True)["horas"]["remediacion"], estimar(iac=False)["horas"]["remediacion"])


class CifrasP13(unittest.TestCase):
    def test_copia_igual_a_p13(self):
        if not P13_VIVO.exists():
            self.skipTest("pp13 no está al lado")
        vivo = json.loads(P13_VIVO.read_text(encoding="utf-8"))
        for k in ("controles_comprobados", "sembrados_total", "sembrados_detectados"):
            self.assertEqual(LAB[k], vivo[k], k)
        for f in ("antes", "despues"):
            self.assertEqual(LAB[f]["pct_controles"], vivo[f]["pct_controles"])
            self.assertEqual(LAB[f]["recursos_publicos_no_intencionados"], vivo[f]["recursos_publicos_no_intencionados"])

    def test_textos_de_negocio_usan_las_cifras_reales(self):
        a, d = LAB["antes"]["pct_controles"], LAB["despues"]["pct_controles"]
        for f in ("PROSPECCION.md", "TEXTOS-PLATAFORMAS.md"):
            t = (ROOT / "negocio" / f).read_text(encoding="utf-8")
            self.assertIn(f"{a}% → {d}%", t, f)
            self.assertIn(f"{LAB['sembrados_detectados']} of {LAB['sembrados_total']}", t, f)
            self.assertIn(f"{LAB['controles_comprobados']} controls", t, f)


class Canal(unittest.TestCase):
    """Ajuste de la lista auditada: solo como subcontratista de firmas, nunca venta directa, sin el título vCISO para Jeremy."""

    def test_sin_titulo_vciso_para_jeremy(self):
        pat = re.compile(r"(Jeremy[^.\n]{0,40}\bv?CISO\b|\bas (a|your) (fractional )?v?CISO\b|\bcomo (su )?v?CISO\b)", re.I)
        for p in [*(ROOT / "negocio").glob("*.md"), ROOT / "scripts" / "build_site.py", ROOT / "README.md", ROOT / "README.en.md"]:
            self.assertFalse(pat.search(p.read_text(encoding="utf-8")), p.name)

    def test_pagina_se_dirige_a_firmas(self):
        from scripts.build_site import T
        for lang in ("en", "es"):
            self.assertRegex(T[lang]["kick"], "CPA")
            self.assertRegex(T[lang]["kick"], "vCISO")
        self.assertIn("never sell to your clients", T["en"]["hero"])
        self.assertIn("Nunca le vendo a sus clientes", T["es"]["hero"])

    def test_tarifa_en_rango_de_la_lista(self):
        self.assertEqual((K.TARIFA_MIN, K.TARIFA_MAX), (25, 40))


class Textos(unittest.TestCase):
    def archivos(self):
        for base in ("negocio", "web", "scripts", "soc2"):
            for p in (ROOT / base).rglob("*"):
                if p.suffix in (".md", ".csv", ".py", ".js", ".html", ".css"):
                    yield p
        yield from (ROOT / x for x in ("README.md", "README.en.md", "AGENTS.md", "DECISIONES.md", "PENDIENTES.md") if (ROOT / x).exists())

    def test_sin_palabras_prohibidas(self):
        malos = [(p.name, m.group(0)) for p in self.archivos() for m in PROHIBIDAS.finditer(p.read_text(encoding="utf-8"))]
        self.assertFalse(malos, malos)

    def test_sin_correos_privados(self):
        for p in self.archivos():
            t = p.read_text(encoding="utf-8").lower()
            for x in PRIVADOS:
                self.assertNotIn(x, t, p.name)


if __name__ == "__main__":
    unittest.main()
