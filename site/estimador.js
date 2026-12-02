// Estimador de horas para la firma: misma lógica que soc2/estimador.py (los tests comparan las dos con node).
// No envía nada a ningún servidor: el botón abre un correo con el alcance.
"use strict";
const N12 = {
  techo(num, den) {
    return Math.ceil(num / den);
  },
  ent(x, lo, hi, defecto) {
    let v = Math.trunc(Number.parseFloat(x));
    if (!Number.isFinite(v)) v = defecto;
    return Math.max(lo, Math.min(hi, v));
  },
  estimar(k, cuentas, regiones, controlesFallando, iac, tipo, meses, tarifa) {
    const c = N12.ent(cuentas, 1, 10, 1);
    const r = N12.ent(regiones, 1, 4, 1);
    const f = N12.ent(controlesFallando, 0, 25, 15);
    const t = N12.ent(tarifa, k.TARIFA_MIN, k.TARIFA_MAX, k.TARIFA_DEFECTO);
    const m = tipo === "II" ? N12.ent(meses, 3, 12, 6) : 0;
    const horas = {
      diagnostico: k.DIAG_BASE + k.DIAG_CUENTA * (c - 1) + k.DIAG_REGION * (r - 1),
      remediacion: N12.techo(k.REMED_POR_CONTROL_MEDIAS * f * (iac ? 4 : 5) * (10 + 3 * (c - 1)), 2 * 4 * 10),
      evidencias: k.EVID_BASE + k.EVID_CUENTA * (c - 1),
      politicas: k.POLITICAS,
      observacion: k.OBS_POR_MES * m,
    };
    const proyecto = horas.diagnostico + horas.remediacion + horas.evidencias + horas.politicas;
    const total = proyecto + horas.observacion;
    return { horas, total_horas: total, tarifa: t, costo: total * t, semanas_proyecto: N12.techo(proyecto, k.HORAS_SEMANA), meses_observacion: m };
  },
};
if (typeof module !== "undefined") module.exports = N12;

if (typeof document !== "undefined") {
  const f = document.getElementById("estimador");
  if (f) {
    const k = JSON.parse(document.getElementById("datos-estimador").textContent);
    const lang = document.documentElement.lang === "es" ? "es" : "en";
    const num = (x) => x.toLocaleString(lang === "es" ? "es-ES" : "en-US", { useGrouping: "always" });
    const leer = () => {
      const d = new FormData(f);
      return N12.estimar(k, d.get("cuentas"), d.get("regiones"), d.get("controles"), d.get("iac") === "si", d.get("tipo"), d.get("meses"), d.get("tarifa"));
    };
    const pintar = () => {
      const r = leer();
      document.getElementById("f-meses").disabled = new FormData(f).get("tipo") !== "II";
      Object.keys(r.horas).forEach((x) => {
        document.getElementById(`h-${x}`).textContent = `${r.horas[x]} h`;
      });
      document.getElementById("e-total").textContent = `${r.total_horas} h`;
      document.getElementById("e-costo").textContent = `US$${num(r.costo)}`;
      document.getElementById("e-tarifa").textContent = `US$${r.tarifa}/h`;
      document.getElementById("e-semanas").textContent = k.textos.semanas.replace("{s}", r.semanas_proyecto) + (r.meses_observacion ? k.textos.obs.replace("{m}", r.meses_observacion) : "");
    };
    f.addEventListener("input", pintar);
    f.addEventListener("change", pintar);
    pintar();
    f.addEventListener("submit", (ev) => {
      ev.preventDefault();
      const r = leer();
      const lineas = [...f.querySelectorAll("[data-etiqueta]")].map((el) => `${el.dataset.etiqueta}: ${el.tagName === "SELECT" ? el.selectedOptions[0].textContent : el.value}`);
      Object.keys(r.horas).forEach((x) => lineas.push(`${k.fases[x][lang]}: ${r.horas[x]} h`));
      lineas.push(`Total: ${r.total_horas} h × US$${r.tarifa}/h = US$${num(r.costo)}`);
      const asunto = encodeURIComponent(lang === "es" ? "Estimación de preparación SOC 2 (subcontratación)" : "SOC 2 readiness estimate (subcontracting)");
      window.location.href = `mailto:jeremy@jeiperdservices.com?subject=${asunto}&body=${encodeURIComponent(lineas.join("\n"))}`;
    });
  }
}
