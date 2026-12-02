"""Estimador de horas para la firma que subcontrata (fuente única: la página lo incrusta; web/estimador.js repite la lógica
y los tests comparan las dos con node). Todas las horas y la tarifa son [inferencia]: Jeremy debe aprobarlas.

Solo enteros y divisiones con techo, para que JS y Python den exactamente lo mismo.
"""
from __future__ import annotations

TARIFA_MIN, TARIFA_MAX, TARIFA_DEFECTO = 25, 40, 35   # US$/h acordados con la firma (lista auditada: $25–40/h)
HORAS_SEMANA = 15                                       # capacidad que Jeremy reserva por cliente [inferencia]
DIAG_BASE, DIAG_CUENTA, DIAG_REGION = 6, 2, 1           # diagnóstico de brechas
REMED_POR_CONTROL_MEDIAS = 3                            # 1,5 h por control fallido (en medias horas)
EVID_BASE, EVID_CUENTA = 4, 1                           # recolector + ejecución semanal por OIDC
POLITICAS = 6                                           # adaptar las 5 plantillas con el cliente
OBS_POR_MES = 3                                         # Type II: revisión semanal de evidencias + revisión trimestral de accesos

FASES = {
    "diagnostico": {"es": "Diagnóstico de brechas", "en": "Gap assessment"},
    "remediacion": {"es": "Remediación con IaC", "en": "IaC remediation"},
    "evidencias": {"es": "Evidencias automáticas", "en": "Automated evidence"},
    "politicas": {"es": "Políticas", "en": "Policies"},
    "observacion": {"es": "Acompañamiento del periodo de observación", "en": "Observation-period support"},
}


def _techo(num: int, den: int) -> int:
    return -(-num // den)


def _ent(x, lo, hi, defecto):
    try:
        v = int(float(x))
    except (TypeError, ValueError, OverflowError):
        v = defecto
    return max(lo, min(hi, v))


def estimar(cuentas=1, regiones=1, controles_fallando=15, iac=False, tipo="I", meses=0, tarifa=TARIFA_DEFECTO) -> dict:
    c = _ent(cuentas, 1, 10, 1)
    r = _ent(regiones, 1, 4, 1)
    f = _ent(controles_fallando, 0, 25, 15)
    t = _ent(tarifa, TARIFA_MIN, TARIFA_MAX, TARIFA_DEFECTO)
    m = _ent(meses, 3, 12, 6) if tipo == "II" else 0
    horas = {
        "diagnostico": DIAG_BASE + DIAG_CUENTA * (c - 1) + DIAG_REGION * (r - 1),
        # 1,5 h por control × 1,25 sin IaC previa × (1 + 0,3 por cuenta adicional)
        "remediacion": _techo(REMED_POR_CONTROL_MEDIAS * f * (4 if iac else 5) * (10 + 3 * (c - 1)), 2 * 4 * 10),
        "evidencias": EVID_BASE + EVID_CUENTA * (c - 1),
        "politicas": POLITICAS,
        "observacion": OBS_POR_MES * m,
    }
    proyecto = horas["diagnostico"] + horas["remediacion"] + horas["evidencias"] + horas["politicas"]
    total = proyecto + horas["observacion"]
    return {"horas": horas, "total_horas": total, "tarifa": t, "costo": total * t, "semanas_proyecto": _techo(proyecto, HORAS_SEMANA), "meses_observacion": m}
