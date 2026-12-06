"""Gera, a partir de um único modelo de dados, todos os artefatos gráficos do
projeto CliniRede:

* modelo BIM aberto IFC4 (bim/clinica_cabeamento.ifc), validado com ifcopenshell;
* plantas baixas dos dois pavimentos, extraídas das mesmas coordenadas do modelo;
* diagrama de hierarquia dos subsistemas (NBR 14565:2025, 5.4);
* corte esquemático da prumada (NBR 16415:2021, Anexos C e D);
* vista 3D renderizada a partir da geometria do próprio arquivo IFC;
* tabela de enlaces (apêndice LaTeX) e métricas usadas no relatório (JSON).

Uso:  python3 scripts/gerar_plantas_e_bim.py
Dependências: matplotlib, numpy, ifcopenshell (pip install ifcopenshell)
"""
import json
import math
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.patches as patches  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FIG_DIR = os.path.join(BASE, "relatorio_latex", "figuras")
TEX_DIR = os.path.join(BASE, "relatorio_latex", "capitulos")
BIM_DIR = os.path.join(BASE, "bim")
for d in (FIG_DIR, BIM_DIR):
    os.makedirs(d, exist_ok=True)

# ---------------------------------------------------------------------------
# 1. MODELO DE DADOS ÚNICO (coordenadas em metros, origem no canto SO)
# ---------------------------------------------------------------------------
COMPRIMENTO, LARGURA = 20.0, 12.0
PE_DIREITO = 3.5          # altura entre pisos acabados
Z_ELETROCALHA = 3.0       # eletrocalha no entreforro (forro a 2,70 m)
Z_TOMADA = 0.30           # tomadas de parede
Z_TETO = 2.70             # câmeras e APs fixados no forro
Y_CORR_0, Y_CORR_1 = 5.5, 7.5
Y_CALHA = 6.5
X_CALHA_0, X_CALHA_1 = 2.8, 19.6   # a escada ocupa o início do corredor
RESERVA_RACK = 3.0        # reserva técnica (sobra) no distribuidor
RESERVA_TO = 0.3          # reserva técnica na caixa da tomada

# Sala técnica (ER no térreo, TR no 1º andar) – mesma projeção vertical
SALA_TEC = dict(x0=8.0, x1=11.5, y0=7.5, y1=12.0)        # 3,50 m x 4,50 m
PORTA = dict(x0=9.25, x1=10.25)                            # 1,00 m x 2,10 m
RACK = {"terreo": dict(x0=9.45, x1=10.05, y0=9.4, y1=10.2, h=2.0, nome="Rack 19\" 42U 600x800 mm"),
        "primeiro_andar": dict(x0=9.45, x1=10.05, y0=9.4, y1=10.0, h=1.2, nome="Rack 19\" 24U 600x600 mm")}
NOBREAK = {"terreo": dict(x0=10.6, x1=11.05, y0=9.4, y1=10.1, h=0.8),
           "primeiro_andar": dict(x0=10.6, x1=11.0, y0=9.4, y1=9.9, h=0.6)}
SHAFTS = [dict(x0=8.2, x1=8.8, y0=11.8, y1=12.0, nome="Shaft A (backbone)"),
          dict(x0=10.7, x1=11.3, y0=11.8, y1=12.0, nome="Shaft B (reserva)")]
X_RAMAL = 9.75            # ramal da eletrocalha que entra na sala técnica
PP_Z = 1.6                # altura média dos patch panels no rack

PAVIMENTOS = {
    "terreo": {
        "nome": "Pavimento Térreo",
        "sigla": "T",
        "sala_tec": "Sala de Equipamentos (ER) - BD + FD do térreo",
        "salas": [
            # nome, x0, x1, y0, y1, lista de TOs (x, y) em parede
            ("Consultório 01", 0.0, 4.0, 7.5, 12.0, [(1.0, 11.8), (3.0, 11.8)]),
            ("Consultório 02", 4.0, 8.0, 7.5, 12.0, [(5.0, 11.8), (7.0, 11.8)]),
            ("Sala de Equipamentos (ER)", 8.0, 11.5, 7.5, 12.0, [(8.2, 8.4), (8.2, 8.9)]),
            ("Consultório 03", 11.5, 15.75, 7.5, 12.0, [(12.5, 11.8), (14.75, 11.8)]),
            ("Consultório 04", 15.75, 20.0, 7.5, 12.0, [(16.75, 11.8), (19.0, 11.8)]),
            ("Recepção e Triagem", 0.0, 7.0, 0.0, 5.5,
             [(1.0, 3.2), (1.6, 3.2), (2.6, 3.2), (3.2, 3.2), (4.2, 3.2), (4.8, 3.2),
              (5.8, 3.2), (6.4, 3.2), (6.8, 0.2)]),
            ("Triagem / Pré-consulta", 7.0, 10.0, 0.0, 5.5, [(7.8, 0.2), (9.2, 0.2)]),
            ("Laboratório de Coleta", 10.0, 13.0, 0.0, 5.5, [(10.8, 0.2), (12.2, 0.2)]),
            ("Sala de ECG", 13.0, 16.5, 0.0, 5.5, [(14.0, 0.2), (15.5, 0.2)]),
            ("Sala de Ultrassonografia", 16.5, 20.0, 0.0, 5.5, [(17.5, 0.2), (19.0, 0.2)]),
        ],
        "cameras": [(0.4, 0.4, "Recepção"), (3.6, 0.4, "Entrada principal"),
                    (3.2, 7.2, "Corredor oeste"), (19.4, 7.2, "Corredor leste")],
        "aps": [(5.0, 6.0, "Corredor oeste"), (15.0, 6.0, "Corredor leste")],
    },
    "primeiro_andar": {
        "nome": "1º Pavimento",
        "sigla": "A",
        "sala_tec": "Sala de Telecomunicações (TR) - FD do 1º andar",
        "salas": [
            ("Consultório 05", 0.0, 4.0, 7.5, 12.0, [(1.0, 11.8), (3.0, 11.8)]),
            ("Consultório 06", 4.0, 8.0, 7.5, 12.0, [(5.0, 11.8), (7.0, 11.8)]),
            ("Sala de Telecomunicações (TR)", 8.0, 11.5, 7.5, 12.0, []),
            ("Consultório 07", 11.5, 15.75, 7.5, 12.0, [(12.5, 11.8), (14.75, 11.8)]),
            ("Consultório 08", 15.75, 20.0, 7.5, 12.0, [(16.75, 11.8), (19.0, 11.8)]),
            ("Recepção / Espera", 0.0, 4.0, 0.0, 5.5, [(1.4, 0.2), (2.4, 0.2)]),
            ("Faturamento e Financeiro", 4.0, 10.0, 0.0, 5.5,
             [(4.8, 3.2), (5.4, 3.2), (6.4, 3.2), (7.0, 3.2), (8.0, 3.2), (8.6, 3.2),
              (5.4, 0.2), (8.6, 0.2)]),
            ("Suporte de TI", 10.0, 13.0, 0.0, 5.5, [(10.6, 0.2), (11.2, 0.2), (11.8, 0.2), (12.4, 0.2)]),
            ("Diretoria Clínica", 13.0, 16.5, 0.0, 5.5, [(13.6, 0.2), (14.2, 0.2), (15.6, 0.2), (16.2, 0.2)]),
            ("Reuniões / Telemedicina", 16.5, 20.0, 0.0, 5.5, [(16.7, 1.6), (16.7, 2.2), (19.8, 1.6), (19.8, 2.2)]),
        ],
        "cameras": [(0.4, 0.4, "Recepção / Espera"), (3.2, 7.2, "Corredor oeste"),
                    (19.4, 7.2, "Corredor leste"), (9.6, 0.4, "Faturamento (caixa)")],
        "aps": [(5.0, 6.0, "Corredor oeste"), (15.0, 6.0, "Corredor leste")],
    },
}
ESCADA = dict(x0=0.0, x1=2.5, y0=5.5, y1=7.5)


def gerar_enlaces():
    """Lista todos os enlaces permanentes com identificação e comprimento."""
    enlaces = []
    for chave, pav in PAVIMENTOS.items():
        rack = RACK[chave]
        rx, ry = (rack["x0"] + rack["x1"]) / 2, (rack["y0"] + rack["y1"]) / 2
        itens = []
        for nome, *_r, tos in pav["salas"]:
            for (x, y) in tos:
                itens.append(("TO", nome, x, y, Z_TOMADA))
        for x, y, local in pav["cameras"]:
            itens.append(("CFTV", local, x, y, Z_TETO))
        for x, y, local in pav["aps"]:
            itens.append(("AP", local, x, y, Z_TETO))
        for i, (tipo, local, x, y, z) in enumerate(itens, start=1):
            if abs(x - rx) < 2.0 and SALA_TEC["y0"] <= y <= SALA_TEC["y1"]:
                # tomada dentro da própria sala técnica: sobe do rack e desce na parede
                comp = (Z_ELETROCALHA - PP_Z) + abs(x - rx) + abs(y - ry) + (Z_ELETROCALHA - z)
            else:
                comp = ((Z_ELETROCALHA - PP_Z) + abs(ry - Y_CALHA) + abs(x - X_RAMAL)
                        + abs(y - Y_CALHA) + (Z_ELETROCALHA - z))
            comp += RESERVA_RACK + RESERVA_TO
            painel = (i - 1) // 24 + 1
            porta = (i - 1) % 24 + 1
            enlaces.append(dict(
                id=f"{pav['sigla']}-PP{painel}-{porta:02d}", pavimento=pav["nome"], chave=chave,
                tipo=tipo, local=local, x=x, y=y, z=z, comprimento=round(comp, 1)))
    return enlaces


ENLACES = gerar_enlaces()

# Cores
C_WALL, C_ROOM, C_CORR = "#2c3e50", "#ecf0f1", "#f8f9fa"
C_TEC, C_TRAY, C_RACK, C_SHAFT = "#d4e6f1", "#e74c3c", "#2980b9", "#8e44ad"
C_TO, C_AP, C_CAM, C_UPS = "#27ae60", "#d35400", "#16a085", "#7f8c8d"


# ---------------------------------------------------------------------------
# 2. PLANTAS BAIXAS
# ---------------------------------------------------------------------------
def desenhar_planta(chave):
    pav = PAVIMENTOS[chave]
    fig, ax = plt.subplots(figsize=(16, 10.5), dpi=250)
    ax.set_xlim(-1.3, 21)
    ax.set_ylim(-2.2, 13.6)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(patches.Rectangle((0, Y_CORR_0), COMPRIMENTO, Y_CORR_1 - Y_CORR_0, fc=C_CORR, ec="none"))
    ax.text(15.0, 7.15, "CORREDOR DE CIRCULAÇÃO", ha="center", fontsize=7, color="#95a5a6")
    # escada
    ax.add_patch(patches.Rectangle((ESCADA["x0"], ESCADA["y0"]), 2.5, 2.0, fc="#fdf2e9", ec=C_WALL, lw=1.2))
    for k in range(1, 10):
        xx = ESCADA["x0"] + k * 0.25
        ax.plot([xx, xx], [ESCADA["y0"], ESCADA["y1"]], color="#b9770e", lw=0.6)
    ax.text(1.25, 6.5, "ESCADA", ha="center", va="center", fontsize=7, fontweight="bold", color="#784212",
            bbox=dict(fc="white", ec="none", pad=1))

    tos_por_sala = {}
    for e in ENLACES:
        if e["chave"] == chave and e["tipo"] == "TO":
            tos_por_sala[e["local"]] = tos_por_sala.get(e["local"], 0) + 1

    for nome, x0, x1, y0, y1, tos in pav["salas"]:
        tecnica = "(ER)" in nome or "(TR)" in nome
        ax.add_patch(patches.Rectangle((x0, y0), x1 - x0, y1 - y0, fc=C_TEC if tecnica else C_ROOM,
                                       ec="#1b4f72" if tecnica else C_WALL, lw=2.2 if tecnica else 1.4))
        n = tos_por_sala.get(nome, 0)
        rot = nome.replace(" (ER)", "\n(ER)").replace(" (TR)", "\n(TR)").replace(" e ", " e\n", 1) \
            if len(nome) > 18 else nome
        sub = f"{n} TOs" if n else ""
        if tecnica:
            sigla = "ER" if "(ER)" in nome else "TR"
            ax.text((x0 + x1) / 2, 11.4, f"{sigla} {x1 - x0:.2f} x {y1 - y0:.2f} m".replace(".", ","),
                    ha="center", va="center", fontsize=7, fontweight="bold", color="#154360")
            continue
        ty = (y0 + y1) / 2 if y0 > 6 else 4.55
        ax.text((x0 + x1) / 2, ty, rot + ("\n" + sub if sub else ""), ha="center", va="center",
                fontsize=7.6, fontweight="bold", color="#2c3e50", linespacing=1.15)

    # sala técnica: rack, nobreak, shafts, porta
    r, u = RACK[chave], NOBREAK[chave]
    ax.add_patch(patches.Rectangle((r["x0"], r["y0"]), r["x1"] - r["x0"], r["y1"] - r["y0"], fc=C_RACK, ec="black", lw=1.2))
    ax.text((r["x0"] + r["x1"]) / 2, (r["y0"] + r["y1"]) / 2, "42U" if chave == "terreo" else "24U",
            ha="center", va="center", color="white", fontsize=6, fontweight="bold")
    ax.add_patch(patches.Rectangle((u["x0"], u["y0"]), u["x1"] - u["x0"], u["y1"] - u["y0"], fc=C_UPS, ec="black", lw=1))
    ax.text((u["x0"] + u["x1"]) / 2, (u["y0"] + u["y1"]) / 2, "UPS", ha="center", va="center", color="white", fontsize=5)
    # área livre frontal mínima de 0,90 m (NBR 16415 5.11.4.2 c)
    ax.add_patch(patches.Rectangle((r["x0"] - 0.15, r["y0"] - 0.9), (r["x1"] - r["x0"]) + 0.3, 0.9,
                                   fc="none", ec=C_RACK, ls=":", lw=1))
    ax.add_patch(patches.Rectangle((r["x0"] - 0.15, r["y1"]), (r["x1"] - r["x0"]) + 0.3, 0.9,
                                   fc="none", ec=C_RACK, ls=":", lw=1))
    for s in SHAFTS:
        ax.add_patch(patches.Rectangle((s["x0"], s["y0"]), s["x1"] - s["x0"], s["y1"] - s["y0"],
                                       fc=C_SHAFT, ec="black", hatch="////", lw=1))
    ax.text(8.5, 12.12, "SH-A", ha="center", va="bottom", fontsize=6, color=C_SHAFT, fontweight="bold")
    ax.text(11.0, 12.12, "SH-B", ha="center", va="bottom", fontsize=6, color=C_SHAFT, fontweight="bold")
    # porta de 1,00 m abrindo para fora (arco)
    ax.plot([PORTA["x0"], PORTA["x1"]], [Y_CORR_1, Y_CORR_1], color="white", lw=3)
    ax.plot([PORTA["x0"], PORTA["x0"]], [Y_CORR_1, Y_CORR_1 - 1.0], color="black", lw=1)
    ax.add_patch(patches.Arc((PORTA["x0"], Y_CORR_1), 2.0, 2.0, theta1=270, theta2=360, color="black", lw=0.8))
    ax.text(10.35, 7.25, "P1 1,00x2,10", fontsize=5, ha="left")

    # eletrocalha principal + ramal
    ax.plot([X_CALHA_0, X_CALHA_1], [Y_CALHA, Y_CALHA], color=C_TRAY, lw=5, solid_capstyle="butt", zorder=3)
    ax.plot([X_RAMAL, X_RAMAL], [Y_CALHA, r["y0"]], color=C_TRAY, lw=4, zorder=3)

    # derivações em eletroduto (tracejado) e dispositivos
    for e in ENLACES:
        if e["chave"] != chave:
            continue
        x, y = e["x"], e["y"]
        if not (SALA_TEC["x0"] < x < SALA_TEC["x1"] and y > SALA_TEC["y0"]):
            ax.plot([x, x], [Y_CALHA, y], color=C_TRAY, lw=0.7, ls="--", alpha=0.75, zorder=2)
        if e["tipo"] == "TO":
            ax.plot(x, y, "o", ms=6, color=C_TO, mec="black", mew=0.8, zorder=5)
        elif e["tipo"] == "CFTV":
            ax.plot(x, y, "^", ms=8, color=C_CAM, mec="black", zorder=5)
        else:
            ax.plot(x, y, "*", ms=14, color=C_AP, mec="black", zorder=5)

    # cotas
    ax.annotate("", xy=(0, -0.55), xytext=(20, -0.55), arrowprops=dict(arrowstyle="<->", lw=1.1))
    ax.text(10, -0.75, "20,00 m", ha="center", va="top", fontsize=9, fontweight="bold")
    ax.annotate("", xy=(-0.55, 0), xytext=(-0.55, 12), arrowprops=dict(arrowstyle="<->", lw=1.1))
    ax.text(-0.75, 6, "12,00 m", ha="right", va="center", rotation=90, fontsize=9, fontweight="bold")
    ax.plot([20.4, 20.4], [0, 0], alpha=0)
    # escala gráfica
    for k in range(5):
        ax.add_patch(patches.Rectangle((15 + k, -1.6), 1, 0.15, fc="black" if k % 2 == 0 else "white", ec="black", lw=0.6))
    ax.text(15, -1.75, "0", fontsize=6, ha="center", va="top")
    ax.text(20, -1.75, "5 m", fontsize=6, ha="center", va="top")

    n_tot = sum(1 for e in ENLACES if e["chave"] == chave)
    ax.text(10, 13.1, f"PLANTA BAIXA - {pav['nome'].upper()} (240 m²) - {n_tot} PONTOS\n"
                      "Projeto de Cabeamento Estruturado - Clínica CliniRede",
            ha="center", va="center", fontsize=12, fontweight="bold", color="#1a252f")

    leg = [
        (plt.Line2D([0], [0], color=C_TRAY, lw=5), "Eletrocalha perfurada 100x50 mm (entreforro, h = 3,00 m)"),
        (plt.Line2D([0], [0], color=C_TRAY, lw=1, ls="--"), "Derivação em eletroduto 1\" até a tomada"),
        (plt.Line2D([0], [0], marker="o", color="w", mfc=C_TO, ms=8, mec="black"), "Tomada RJ-45 Cat6 (TO), h = 0,30 m"),
        (plt.Line2D([0], [0], marker="^", color="w", mfc=C_CAM, ms=9, mec="black"), "Câmera CFTV IP PoE (áreas comuns)"),
        (plt.Line2D([0], [0], marker="*", color="w", mfc=C_AP, ms=12, mec="black"), "Access point Wi-Fi 6 (forro)"),
        (patches.Rectangle((0, 0), 1, 1, fc=C_RACK), "Rack 19\" / UPS (cinza)"),
        (patches.Rectangle((0, 0), 1, 1, fc=C_SHAFT, hatch="////"), "Shaft 200x600 mm (NBR 16415, Tab. C.1)"),
        (patches.Rectangle((0, 0), 1, 1, fc="none", ec=C_RACK, ls=":"), "Área livre de 0,90 m (NBR 16415, 5.11.4.2)"),
    ]
    ax.legend([i[0] for i in leg], [i[1] for i in leg], loc="lower left", bbox_to_anchor=(0.0, -0.02),
              ncol=2, fontsize=7.2, frameon=True)
    out = os.path.join(FIG_DIR, f"planta_baixa_{chave}.png")
    plt.savefig(out, bbox_inches="tight")
    plt.close()
    print("planta:", out)


# ---------------------------------------------------------------------------
# 3. DIAGRAMA DE HIERARQUIA
# ---------------------------------------------------------------------------
def desenhar_diagrama_hierarquia(metr):
    fig, ax = plt.subplots(figsize=(14, 8), dpi=250)
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 10)
    ax.axis("off")
    ax.text(7, 9.6, "HIERARQUIA DOS SUBSISTEMAS DE CABEAMENTO (ABNT NBR 14565:2025, 5.4)",
            ha="center", fontsize=13, fontweight="bold", color="#2c3e50")

    def caixa(x, y, w, h, fc, ec, titulo, corpo, ct):
        ax.add_patch(patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.15", fc=fc, ec=ec, lw=2.2))
        ax.text(x + w / 2, y + h - 0.35, titulo, ha="center", va="top", fontsize=8.6, fontweight="bold", color=ct)
        ax.text(x + w / 2, y + h / 2 - 0.25, corpo, ha="center", va="center", fontsize=7.4, linespacing=1.35)

    caixa(0.3, 6.2, 3.0, 2.6, "#fbeee6", "#d35400", "ENTRADA DE FACILIDADES (EF)",
          "Interface com 2 operadoras\n(link principal + redundante)\nDPS e barramento TMGB\n(ABNT NBR 17040)", "#a04000")
    caixa(4.0, 5.6, 4.4, 3.4, "#ebf5fb", "#2980b9", "SALA DE EQUIPAMENTOS (ER) - TÉRREO\nBD + FD do térreo",
          "Rack 19\" 42U | switch 48 PoE+ / 4 SFP+\nFirewall FortiGate 40F | NVR CFTV\n2 patch panels Cat6 (48 portas)\nDIO óptico 24F | UPS 3,0 kVA", "#1b4f72")
    caixa(10.3, 5.6, 3.5, 3.4, "#eafaf1", "#27ae60", "SALA DE TELECOM. (TR) - 1º ANDAR\nFD do 1º andar",
          "Rack 19\" 24U | switch 48 PoE+ / 4 SFP+\n2 patch panels Cat6 (48 portas)\nDIO óptico 24F\nUPS 1,5 kVA", "#196f3d")
    caixa(4.0, 0.9, 4.4, 3.0, "#fdfefe", "#7f8c8d", f"ÁREAS DE TRABALHO - TÉRREO ({metr['pontos_terreo']} PONTOS)",
          f"{metr['tos_terreo']} TOs de usuário + 4 câmeras + 2 APs\n"
          "Cabo Cat6 U/UTP LSZH, interconexão\nEnlace permanente máx.: " + f"{metr['max_terreo']:.1f}".replace(".", ",") + " m", "#2c3e50")
    caixa(10.3, 0.9, 3.5, 3.0, "#fdfefe", "#7f8c8d", f"ÁREAS DE TRABALHO - 1º ANDAR ({metr['pontos_andar']} PONTOS)",
          f"{metr['tos_andar']} TOs de usuário + 4 câmeras + 2 APs\n"
          "Cabo Cat6 U/UTP LSZH, interconexão\nEnlace permanente máx.: " + f"{metr['max_andar']:.1f}".replace(".", ",") + " m", "#2c3e50")

    ax.annotate("", xy=(3.85, 7.4), xytext=(3.45, 7.4), arrowprops=dict(arrowstyle="->", lw=2.5, color="#d35400"))
    ax.annotate("", xy=(10.15, 7.3), xytext=(8.55, 7.3), arrowprops=dict(arrowstyle="<->", lw=3, color="#8e44ad"))
    ax.text(9.35, 7.5, "BACKBONE\nDE EDIFÍCIO", ha="center", va="bottom", fontsize=7.2, fontweight="bold", color="#6c3483")
    ax.text(9.35, 7.1, "OM3 6F (10G)\n+ 4x Cat6A\n(shaft SH-A)", ha="center", va="top", fontsize=6.6, color="#6c3483")
    for xc, cor in ((6.2, "#2980b9"), (12.05, "#27ae60")):
        ax.annotate("", xy=(xc, 4.05), xytext=(xc, 5.45), arrowprops=dict(arrowstyle="<->", lw=2, color=cor))
        ax.text(xc + 0.15, 4.75, "Cabeamento\nhorizontal", ha="left", va="center", fontsize=7, color=cor)
    out = os.path.join(FIG_DIR, "diagrama_hierarquia.png")
    plt.savefig(out, bbox_inches="tight")
    plt.close()
    print("diagrama:", out)


# ---------------------------------------------------------------------------
# 4. CORTE ESQUEMÁTICO DA PRUMADA
# ---------------------------------------------------------------------------
def desenhar_corte_prumada():
    fig, ax = plt.subplots(figsize=(10, 7.5), dpi=250)
    ax.set_xlim(-0.6, 6.4)
    ax.set_ylim(-0.6, 7.9)
    ax.set_aspect("equal")
    ax.axis("off")
    # lajes
    for z in (0.0, PE_DIREITO, 2 * PE_DIREITO):
        ax.add_patch(patches.Rectangle((0, z - 0.15), 6.0, 0.15, fc="#bdc3c7", ec="black", lw=0.8))
    # forros
    for z0 in (0.0, PE_DIREITO):
        ax.plot([0, 6], [z0 + Z_TETO, z0 + Z_TETO], color="#95a5a6", ls="--", lw=0.8)
        ax.text(0.05, z0 + Z_TETO + 0.05, "forro h = 2,70 m", fontsize=6, color="#7f8c8d")
    # shaft SH-A atravessando a laje intermediária com firestop
    sx0, sx1 = 4.8, 5.4
    ax.add_patch(patches.Rectangle((sx0, 0), sx1 - sx0, 2 * PE_DIREITO - 0.15, fc="#f4ecf7", ec=C_SHAFT, lw=1.2, ls="--"))
    ax.add_patch(patches.Rectangle((sx0, PE_DIREITO - 0.15), sx1 - sx0, 0.15, fc="#e67e22", ec="black", lw=0.8, hatch="xxx"))
    ax.annotate("Selagem corta-fogo\n(NBR 16415, Anexo D)", xy=(sx1, PE_DIREITO - 0.07), xytext=(5.55, 2.4),
                fontsize=6.5, arrowprops=dict(arrowstyle="->", lw=0.8))
    # racks
    ax.add_patch(patches.Rectangle((1.6, 0), 0.8, 2.0, fc=C_RACK, ec="black"))
    ax.text(2.0, 1.0, "Rack\n42U\n(BD)", ha="center", va="center", color="white", fontsize=7, fontweight="bold")
    ax.add_patch(patches.Rectangle((1.6, PE_DIREITO), 0.8, 1.2, fc=C_RACK, ec="black"))
    ax.text(2.0, PE_DIREITO + 0.6, "Rack\n24U\n(FD)", ha="center", va="center", color="white", fontsize=7, fontweight="bold")
    # backbone: sobe do rack ER ao leito do shaft, sobe, entra no rack TR
    zt = Z_ELETROCALHA
    xs = (sx0 + sx1) / 2
    ax.plot([2.0, 2.0, xs, xs, 2.0, 2.0], [2.0, zt, zt, PE_DIREITO + zt, PE_DIREITO + zt, PE_DIREITO + 1.2],
            color=C_SHAFT, lw=3)
    ax.text(2.15, zt + 0.12, "OM3 6F + 4x Cat6A (leito 200 mm)", fontsize=6.5, color=C_SHAFT)
    ax.text(sx0 - 0.05, 5.6, "Shaft SH-A\n200x600 mm", fontsize=6.5, color=C_SHAFT, ha="right")
    ax.text(2.55, 0.8, "SALA DE EQUIPAMENTOS (ER)\nTÉRREO", fontsize=7.5, fontweight="bold", color="#1b4f72")
    ax.text(2.55, PE_DIREITO + 0.8, "SALA DE TELECOM. (TR)\n1º ANDAR", fontsize=7.5, fontweight="bold", color="#196f3d")
    ax.annotate("", xy=(-0.3, 0), xytext=(-0.3, PE_DIREITO), arrowprops=dict(arrowstyle="<->", lw=0.9))
    ax.text(-0.4, PE_DIREITO / 2, "3,50 m", rotation=90, ha="right", va="center", fontsize=7)
    ax.text(3.0, 7.55, "CORTE ESQUEMÁTICO DA PRUMADA DE BACKBONE (SH-A)", ha="center", fontsize=10, fontweight="bold")
    out = os.path.join(FIG_DIR, "corte_prumada.png")
    plt.savefig(out, bbox_inches="tight")
    plt.close()
    print("corte:", out)


# ---------------------------------------------------------------------------
# 5. MODELO IFC4
# ---------------------------------------------------------------------------
def gerar_ifc():
    import ifcopenshell
    import ifcopenshell.api
    from ifcopenshell.util.shape_builder import ShapeBuilder

    api = ifcopenshell.api.run
    m = ifcopenshell.file(schema="IFC4")
    projeto = api("root.create_entity", m, ifc_class="IfcProject", name="CliniRede - Cabeamento Estruturado")
    api("unit.assign_unit", m, length={"is_metric": True, "raw": "METERS"},
        area={"is_metric": True, "raw": "SQUARE_METERS"}, volume={"is_metric": True, "raw": "CUBIC_METERS"})
    ctx = api("context.add_context", m, context_type="Model")
    body = api("context.add_context", m, context_type="Model", context_identifier="Body",
               target_view="MODEL_VIEW", parent=ctx)
    sb = ShapeBuilder(m)

    def coloca(prod, x, y, z):
        mat = np.eye(4)
        mat[:3, 3] = (x, y, z)
        api("geometry.edit_object_placement", m, product=prod, matrix=mat)

    def caixa(ifc_class, nome, x0, y0, z0, dx, dy, dz, container, descricao=None, tipo=None, obj_type=None):
        prod = api("root.create_entity", m, ifc_class=ifc_class, name=nome, predefined_type=tipo)
        if descricao:
            prod.Description = descricao
        if obj_type:
            prod.ObjectType = obj_type
        perfil = sb.rectangle(size=(dx, dy))
        solido = sb.extrude(perfil, magnitude=dz)
        rep = sb.get_representation(body, [solido])
        api("geometry.assign_representation", m, product=prod, representation=rep)
        base = container.Elevation if container.is_a("IfcBuildingStorey") and container.Elevation else 0.0
        coloca(prod, x0, y0, z0 + base)
        if ifc_class == "IfcSpace":   # espaços são agregados ao pavimento, não contidos
            api("aggregate.assign_object", m, products=[prod], relating_object=container)
        else:
            api("spatial.assign_container", m, products=[prod], relating_structure=container)
        return prod

    def pset(prod, nome, props):
        p = api("pset.add_pset", m, product=prod, name=nome)
        api("pset.edit_pset", m, pset=p, properties=props)

    site = api("root.create_entity", m, ifc_class="IfcSite", name="Lote - São Luís/MA")
    predio = api("root.create_entity", m, ifc_class="IfcBuilding", name="Clínica Médica CliniRede")
    api("aggregate.assign_object", m, products=[site], relating_object=projeto)
    api("aggregate.assign_object", m, products=[predio], relating_object=site)

    shaft_slab = []
    for nivel, (chave, pav) in enumerate(PAVIMENTOS.items()):
        z = nivel * PE_DIREITO
        st = api("root.create_entity", m, ifc_class="IfcBuildingStorey", name=pav["nome"])
        st.Elevation = z
        coloca(st, 0, 0, z)
        api("aggregate.assign_object", m, products=[st], relating_object=predio)

        laje = caixa("IfcSlab", f"Laje {pav['nome']}", 0, 0, -0.15, COMPRIMENTO, LARGURA, 0.15, st, tipo="FLOOR")
        if nivel == 1:
            shaft_slab.append(laje)
        # paredes externas
        t = 0.15
        for nome, x0, y0, dx, dy in (("Fachada sul", 0, -t, COMPRIMENTO, t), ("Fachada norte", 0, LARGURA, COMPRIMENTO, t),
                                     ("Fachada oeste", -t, -t, t, LARGURA + 2 * t), ("Fachada leste", COMPRIMENTO, -t, t, LARGURA + 2 * t)):
            caixa("IfcWall", nome, x0, y0, 0, dx, dy, PE_DIREITO - 0.15, st, tipo="SOLIDWALL")
        # paredes do corredor
        ti = 0.10
        caixa("IfcWall", "Parede corredor sul", 0, Y_CORR_0 - ti / 2, 0, COMPRIMENTO, ti, Z_TETO, st, tipo="PARTITIONING")
        caixa("IfcWall", "Parede corredor norte", 0, Y_CORR_1 - ti / 2, 0, COMPRIMENTO, ti, Z_TETO, st, tipo="PARTITIONING")
        # divisórias e espaços
        for nome, x0, x1, y0, y1, _ in pav["salas"]:
            if x0 > 0:
                caixa("IfcWall", f"Divisória {nome}", x0 - ti / 2, y0, 0, ti, y1 - y0, Z_TETO, st, tipo="PARTITIONING")
            esp = caixa("IfcSpace", nome, x0, y0, 0, x1 - x0, y1 - y0, Z_TETO, st, tipo="INTERNAL")
            pset(esp, "Pset_SpaceCommon", {"Reference": nome, "IsExternal": False})
        caixa("IfcSpace", "Corredor", 0, Y_CORR_0, 0, COMPRIMENTO, Y_CORR_1 - Y_CORR_0, Z_TETO, st, tipo="INTERNAL")
        caixa("IfcStair", "Escada", ESCADA["x0"], ESCADA["y0"], 0, 2.5, 2.0, 0.2, st, tipo="STRAIGHT_RUN_STAIR")
        porta = caixa("IfcDoor", "P1 - Porta da sala técnica (1,00 x 2,10 m)", PORTA["x0"], Y_CORR_1 - 0.05, 0,
                      1.0, 0.05, 2.10, st, tipo="DOOR")
        porta.OverallWidth, porta.OverallHeight = 1.0, 2.1

        # rack, UPS, switch
        r = RACK[chave]
        rack = caixa("IfcBuildingElementProxy", f"Rack {'BD' if nivel == 0 else 'FD'}", r["x0"], r["y0"], 0,
                     r["x1"] - r["x0"], r["y1"] - r["y0"], r["h"], st, tipo="USERDEFINED", obj_type=r["nome"])
        pset(rack, "CliniRede_Distribuidor", {"Distribuidor": "BD + FD térreo" if nivel == 0 else "FD 1º andar",
                                              "PatchPanels": "2 x 24 portas Cat6", "Conexao": "Interconexão (NBR 14565, 5.4.3)"})
        u = NOBREAK[chave]
        caixa("IfcElectricFlowStorageDevice", "UPS senoidal " + ("3,0 kVA" if nivel == 0 else "1,5 kVA"),
              u["x0"], u["y0"], 0, u["x1"] - u["x0"], u["y1"] - u["y0"], u["h"], st, tipo="UPS")
        # eletrocalhas
        caixa("IfcCableCarrierSegment", "Eletrocalha principal do corredor 100x50 mm", X_CALHA_0, Y_CALHA - 0.05,
              Z_ELETROCALHA, X_CALHA_1 - X_CALHA_0, 0.10, 0.05, st, tipo="CABLETRAYSEGMENT")
        caixa("IfcCableCarrierSegment", "Ramal da eletrocalha até o rack", X_RAMAL - 0.05, Y_CALHA, Z_ELETROCALHA,
              0.10, r["y0"] - Y_CALHA, 0.05, st, tipo="CABLETRAYSEGMENT")
        # shafts (espaços verticais de prumada)
        for s in SHAFTS:
            caixa("IfcSpace", s["nome"], s["x0"], s["y0"], 0, s["x1"] - s["x0"], s["y1"] - s["y0"],
                  PE_DIREITO - 0.15, st, tipo="SPACE", obj_type="SHAFT 200x600 mm")
        # pontos de telecomunicações
        for e in ENLACES:
            if e["chave"] != chave:
                continue
            if e["tipo"] == "TO":
                prod = caixa("IfcOutlet", f"TO {e['id']}", e["x"] - 0.06, e["y"] - 0.02, e["z"], 0.12, 0.04, 0.12,
                             st, tipo="DATAOUTLET")
            elif e["tipo"] == "CFTV":
                prod = caixa("IfcAudioVisualAppliance", f"Câmera {e['id']}", e["x"] - 0.08, e["y"] - 0.08, e["z"],
                             0.16, 0.16, 0.12, st, tipo="CAMERA")
            else:
                prod = caixa("IfcCommunicationsAppliance", f"AP {e['id']}", e["x"] - 0.12, e["y"] - 0.12, e["z"],
                             0.24, 0.24, 0.05, st, tipo="NETWORKAPPLIANCE")
            pset(prod, "CliniRede_Enlace", {"Identificacao": e["id"], "Ambiente": e["local"],
                                            "Cabo": "Cat6 U/UTP LSZH 4 pares", "Pinagem": "T568A",
                                            "ComprimentoEnlacePermanente_m": float(e["comprimento"])})

    # backbone no shaft A, entre os pavimentos
    s = SHAFTS[0]
    terreo = [x for x in m.by_type("IfcBuildingStorey") if x.Elevation == 0][0]
    for nome, dx in (("Cabo óptico OM3 6F tight buffer (backbone)", 0.0), ("4x cabo Cat6A F/UTP (backbone de contingência)", 0.15)):
        cab = caixa("IfcCableSegment", nome, s["x0"] + 0.15 + dx, s["y0"] + 0.05, 0, 0.05, 0.05,
                    2 * PE_DIREITO - 0.5, terreo, tipo="CABLESEGMENT" if "Cat6A" in nome else "FIBERSEGMENT")
    # aberturas dos shafts na laje do 1º andar com selagem corta-fogo
    for s in SHAFTS:
        ab = api("root.create_entity", m, ifc_class="IfcOpeningElement", name=f"Abertura {s['nome']}")
        rep = sb.get_representation(body, [sb.extrude(sb.rectangle(size=(s["x1"] - s["x0"], s["y1"] - s["y0"])), magnitude=0.3)])
        api("geometry.assign_representation", m, product=ab, representation=rep)
        coloca(ab, s["x0"], s["y0"], PE_DIREITO - 0.2)
        api("feature.add_feature", m, feature=ab, element=shaft_slab[0])
        fs = caixa("IfcBuildingElementProxy", f"Selagem corta-fogo {s['nome']}", s["x0"], s["y0"], PE_DIREITO - 0.15,
                   s["x1"] - s["x0"], s["y1"] - s["y0"], 0.15, terreo, tipo="USERDEFINED",
                   obj_type="Selagem corta-fogo intumescente (NBR 16415 Anexo D)")
    m.header.file_name.name = "clinica_cabeamento.ifc"
    m.header.file_name.author = ("Equipe 10 - Ronaldy Lima Franca; Lua Coimbra Santiago Saunders; "
                                 "Felipe Augusto Sousa de Almada",)
    m.header.file_name.organization = ("UFMA - Engenharia da Computacao",)
    m.header.file_name.preprocessor_version = "IfcOpenShell"
    m.header.file_name.originating_system = "scripts/gerar_plantas_e_bim.py"
    m.header.file_description.description = ("ViewDefinition [ReferenceView]",)
    path = os.path.join(BIM_DIR, "clinica_cabeamento.ifc")
    m.write(path)
    print("ifc:", path, len(list(m)), "entidades")
    return path


def renderizar_ifc(path):
    """Vista 3D isométrica gerada a partir da geometria tesselada do IFC."""
    import ifcopenshell
    import ifcopenshell.geom
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection

    m = ifcopenshell.open(path)
    st = ifcopenshell.geom.settings()
    st.set("use-world-coords", True)
    cores = {"IfcSlab": ("#e5e8e8", 0.35), "IfcWall": ("#7f8c8d", 0.18), "IfcSpace": (None, 0),
             "IfcCableCarrierSegment": (C_TRAY, 1.0), "IfcBuildingElementProxy": (C_RACK, 1.0),
             "IfcOutlet": (C_TO, 1.0), "IfcAudioVisualAppliance": (C_CAM, 1.0), "IfcStair": ("#b9770e", 0.8),
             "IfcCommunicationsAppliance": (C_AP, 1.0), "IfcCableSegment": (C_SHAFT, 1.0),
             "IfcElectricFlowStorageDevice": (C_UPS, 1.0), "IfcDoor": ("#784212", 1.0)}
    formas = []
    it = ifcopenshell.geom.iterator(st, m)
    if it.initialize():
        while True:
            sh = it.get()
            el = m.by_id(sh.id)
            v = np.array(sh.geometry.verts).reshape(-1, 3)
            f = np.array(sh.geometry.faces).reshape(-1, 3)
            formas.append((el, v, f))
            if not it.next():
                break
    fig = plt.figure(figsize=(16, 6.2), dpi=220)
    for k, (titulo, z0) in enumerate((("Pavimento Térreo", 0.0), ("1º Pavimento", PE_DIREITO))):
        ax = fig.add_subplot(1, 2, k + 1, projection="3d")
        for el, v, f in formas:
            cor, alfa = cores.get(el.is_a(), ("#cccccc", 0.3))
            if not cor or alfa <= 0:
                continue
            zc = v[:, 2].mean()
            if el.is_a("IfcCableSegment"):
                if k:
                    continue
                vv = v.copy()
            elif not (z0 - 0.2 <= zc < z0 + PE_DIREITO - 0.2):
                continue
            else:
                vv = v
            vv = vv - np.array([0, 0, z0])
            if el.is_a("IfcWall"):
                nome = el.Name or ""
                alfa = 0.08 if "Fachada" in nome else 0.45
            ax.add_collection3d(Poly3DCollection(vv[f], facecolor=cor, edgecolor="none", alpha=alfa))
        ax.set_xlim(0, 20)
        ax.set_ylim(0, 12)
        ax.set_zlim(-0.2, 3.4)
        ax.set_box_aspect((20, 12, 3.6), zoom=1.05)
        ax.view_init(elev=38, azim=-62)
        ax.set_axis_off()
        ax.set_title(titulo, fontsize=11, fontweight="bold")
    fig.suptitle("Modelo BIM IFC4 - vistas isométricas renderizadas a partir de bim/clinica_cabeamento.ifc",
                 fontsize=12, fontweight="bold")
    out = os.path.join(FIG_DIR, "bim_vista_3d.png")
    plt.savefig(out, bbox_inches="tight")
    plt.close()
    print("3d:", out)


# ---------------------------------------------------------------------------
# 6. MÉTRICAS E APÊNDICE
# ---------------------------------------------------------------------------
def metricas():
    t = [e for e in ENLACES if e["chave"] == "terreo"]
    a = [e for e in ENLACES if e["chave"] == "primeiro_andar"]
    comps = [e["comprimento"] for e in ENLACES]
    # espelhos: tomadas de usuário agrupadas aos pares por ambiente; CFTV/AP em caixa individual
    espelhos = 0
    for pav in PAVIMENTOS.values():
        for *_r, tos in pav["salas"]:
            espelhos += math.ceil(len(tos) / 2)
    espelhos += sum(1 for e in ENLACES if e["tipo"] != "TO")
    # backbone ER -> TR via shaft A (sobe do rack ao leito, vai ao shaft, sobe, desce ao rack)
    s = SHAFTS[0]
    xs, ys = (s["x0"] + s["x1"]) / 2, (s["y0"] + s["y1"]) / 2
    r = RACK["terreo"]
    rx, ry = (r["x0"] + r["x1"]) / 2, (r["y0"] + r["y1"]) / 2
    horiz = abs(rx - xs) + abs(ry - ys)
    backbone = (Z_ELETROCALHA - PP_Z) * 2 + 2 * horiz + PE_DIREITO + 2 * RESERVA_RACK
    tot_cabo = sum(comps)
    d = dict(
        pontos_terreo=len(t), pontos_andar=len(a), pontos=len(ENLACES),
        tos_terreo=sum(1 for e in t if e["tipo"] == "TO"), tos_andar=sum(1 for e in a if e["tipo"] == "TO"),
        max_terreo=max(e["comprimento"] for e in t), max_andar=max(e["comprimento"] for e in a),
        min=min(comps), media=round(sum(comps) / len(comps), 1), cabo_total=round(tot_cabo, 1),
        cabo_com_perdas=round(tot_cabo * 1.10, 1), caixas_305=math.ceil(tot_cabo * 1.10 / 305),
        espelhos=espelhos, backbone=round(backbone, 1),
        calha_m=round(2 * ((X_CALHA_1 - X_CALHA_0) + (RACK["terreo"]["y0"] - Y_CALHA)), 1),
    )
    with open(os.path.join(BASE, "scripts", "metricas_projeto.json"), "w", encoding="utf-8") as f:
        json.dump(d, f, indent=2, ensure_ascii=False)
    print(json.dumps(d, indent=2, ensure_ascii=False))
    return d


def gerar_apendice_enlaces(d):
    linhas = []
    for e in ENLACES:
        tipo = {"TO": "Tomada", "CFTV": "Câmera CFTV", "AP": "Access point"}[e["tipo"]]
        linhas.append(f"{e['id']} & {e['pavimento']} & {e['local']} & {tipo} & "
                      f"{str(e['comprimento']).replace('.', ',')} \\\\")
    tex = r"""% Arquivo gerado automaticamente por scripts/gerar_plantas_e_bim.py - não editar à mão
\chapter*{APÊNDICE A -- Tabela de Enlaces Permanentes}
\addcontentsline{toc}{chapter}{APÊNDICE A -- Tabela de Enlaces Permanentes}
\markboth{APÊNDICE A -- Tabela de Enlaces Permanentes}{}

Os comprimentos a seguir foram calculados a partir das coordenadas do modelo BIM, pelo percurso real do cabo: subida do patch panel até a eletrocalha (1,40~m), ramal até o corredor, trecho longitudinal na eletrocalha, derivação até a parede, descida até a tomada e reservas técnicas de 3,0~m no distribuidor e 0,3~m na tomada. A identificação segue o formato \texttt{Pavimento-Painel-Porta} (T = térreo, A = 1º andar), gravada de forma permanente na tomada e no patch panel, conforme a ABNT NBR 14565:2025, 5.6.5.1~d) e Seção 12.

{\small
\begin{longtable}{@{}lllp{2.6cm}r@{}}
\caption{Identificação e comprimento de cada enlace permanente}\label{tab:enlaces}\\
\toprule
\textbf{ID} & \textbf{Pavimento} & \textbf{Ambiente} & \textbf{Tipo} & \textbf{Comp. (m)} \\
\midrule
\endfirsthead
\toprule
\textbf{ID} & \textbf{Pavimento} & \textbf{Ambiente} & \textbf{Tipo} & \textbf{Comp. (m)} \\
\midrule
\endhead
\midrule
\multicolumn{5}{r}{\textit{continua na próxima página}} \\
\endfoot
\bottomrule
\endlastfoot
""" + "\n".join(linhas) + "\n" + r"\midrule" + "\n" + \
        rf"\multicolumn{{4}}{{l}}{{\textbf{{Total de cabo horizontal ({d['pontos']} enlaces)}}}} & \textbf{{{str(d['cabo_total']).replace('.', ',')}}} \\" + "\n" + \
        r"\end{longtable}}" + "\n"
    out = os.path.join(TEX_DIR, "apendice_a_enlaces.tex")
    with open(out, "w", encoding="utf-8") as f:
        f.write(tex)
    print("apêndice:", out)


if __name__ == "__main__":
    met = metricas()
    desenhar_planta("terreo")
    desenhar_planta("primeiro_andar")
    desenhar_diagrama_hierarquia(met)
    desenhar_corte_prumada()
    caminho = gerar_ifc()
    renderizar_ifc(caminho)
    gerar_apendice_enlaces(met)
