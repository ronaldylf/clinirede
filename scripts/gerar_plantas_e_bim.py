import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

# Diretórios de saída
FIG_DIR = os.path.join(os.path.dirname(__file__), '..', 'relatorio_latex', 'figuras')
BIM_DIR = os.path.join(os.path.dirname(__file__), '..', 'bim')
os.makedirs(FIG_DIR, exist_ok=True)
os.makedirs(BIM_DIR, exist_ok=True)

# Cores padronizadas de engenharia
C_WALL = '#2c3e50'
C_ROOM = '#ecf0f1'
C_CORRIDOR = '#f8f9fa'
C_TRAY = '#e74c3c'      # Eletrocalha (vermelho)
C_RACK = '#2980b9'      # Rack de telecom (azul)
C_SHAFT = '#8e44ad'     # Shaft vertical (roxo)
C_TO = '#27ae60'        # Tomada RJ-45 (verde)
C_AP = '#d35400'        # Access Point Wi-Fi (laranja)
C_CAM = '#16a085'       # Câmera CFTV IP (verde petróleo)

def desenhar_planta(pavimento='terreo'):
    fig, ax = plt.subplots(figsize=(16, 10), dpi=300)
    ax.set_xlim(-1, 22)
    ax.set_ylim(-1, 14)
    ax.set_aspect('equal')
    ax.axis('off')

    # Dimensões gerais da clínica: 20m x 12m
    # Paredes perimetrais externas
    perimetro = patches.Rectangle((0, 0), 20, 12, linewidth=3.5, edgecolor=C_WALL, facecolor='none')
    ax.add_patch(perimetro)

    # Corredor central (Y: 5.5 a 7.5)
    corredor = patches.Rectangle((0, 5.5), 20, 2.0, facecolor=C_CORRIDOR, edgecolor='none')
    ax.add_patch(corredor)

    # Divisões de salas dependendo do pavimento
    if pavimento == 'terreo':
        titulo = "PLANTILHA BAIXA - PAVIMENTO TÉRREO (ÁREA: 240 m²)\nPROJETO DE CABEAMENTO ESTRUTURADO - CLÍNICA CLINIRED"
        
        # Salas Inferiores (Y: 0 a 5.5)
        salas_inf = [
            ("Recepção Geral e Triagem\n(9 TOs RJ-45)", 0, 8),
            ("Triagem Médica\n(2 TOs)", 8, 4),
            ("Lab. Coleta Rápida\n(2 TOs)", 12, 4),
            ("Sala ECG Diagnóstico\n(2 TOs)", 16, 4)
        ]
        for nome, x, w in salas_inf:
            ax.add_patch(patches.Rectangle((x, 0), w, 5.5, facecolor=C_ROOM, edgecolor=C_WALL, lw=1.5))
            ax.text(x + w/2, 2.75, nome, ha='center', va='center', fontsize=9, fontweight='bold', color='#34495e')

        # Salas Superiores (Y: 7.5 a 12)
        # Consultório 1 (0 a 4)
        ax.add_patch(patches.Rectangle((0, 7.5), 4, 4.5, facecolor=C_ROOM, edgecolor=C_WALL, lw=1.5))
        ax.text(2, 9.75, "Consultório 01\n(2 TOs)", ha='center', va='center', fontsize=9, fontweight='bold')

        # Consultório 2 (4 a 8)
        ax.add_patch(patches.Rectangle((4, 7.5), 4, 4.5, facecolor=C_ROOM, edgecolor=C_WALL, lw=1.5))
        ax.text(6, 9.75, "Consultório 02\n(2 TOs)", ha='center', va='center', fontsize=9, fontweight='bold')

        # Sala de Equipamentos (ER / MDF) (8 a 11.5)
        ax.add_patch(patches.Rectangle((8, 7.5), 3.5, 4.5, facecolor='#d4e6f1', edgecolor='#1b4f72', lw=2.2))
        ax.text(9.75, 10.3, "SALA ER / MDF\n(Rack 42U - BD)", ha='center', va='center', fontsize=9, fontweight='bold', color='#154360')
        # Rack 42U
        ax.add_patch(patches.Rectangle((8.6, 8.2), 1.2, 1.2, facecolor=C_RACK, edgecolor='black', lw=1.5))
        ax.text(9.2, 8.8, "RACK\n42U", ha='center', va='center', color='white', fontsize=7, fontweight='bold')

        # Shaft Vertical de Telecomunicações (11.5 a 12.5, Y: 7.5 a 9.5)
        ax.add_patch(patches.Rectangle((11.5, 7.5), 1.0, 2.0, facecolor=C_SHAFT, edgecolor='black', hatch='//', lw=1.5))
        ax.text(12.0, 8.5, "SHAFT\nVERT.", ha='center', va='center', color='white', fontsize=6, fontweight='bold')

        # Consultório 3 (12.5 a 16)
        ax.add_patch(patches.Rectangle((12.5, 7.5), 3.5, 4.5, facecolor=C_ROOM, edgecolor=C_WALL, lw=1.5))
        ax.text(14.25, 9.75, "Consultório 03\n(2 TOs)", ha='center', va='center', fontsize=9, fontweight='bold')

        # Sala de Ultrassom (16 a 20)
        ax.add_patch(patches.Rectangle((16, 7.5), 4, 4.5, facecolor=C_ROOM, edgecolor=C_WALL, lw=1.5))
        ax.text(18, 9.75, "Sala Ultrassom\n(2 TOs DICOM)", ha='center', va='center', fontsize=9, fontweight='bold')

        # Eletrocalha Principal no Corredor (Y = 6.5)
        ax.plot([0.5, 19.5], [6.5, 6.5], color=C_TRAY, lw=4.5, solid_capstyle='round')
        # Ramal para a Sala ER
        ax.plot([9.2, 9.2], [6.5, 8.2], color=C_TRAY, lw=4.0)
        # Derivações para as salas
        for dx in [2, 6, 10, 14, 18]:
            ax.plot([dx, dx], [5.5, 6.5], color=C_TRAY, lw=1.8, ls='--')
            if dx not in [10]:
                ax.plot([dx, dx], [6.5, 7.5], color=C_TRAY, lw=1.8, ls='--')

        # Pontos de Rede TO (círculos verdes)
        pontos_to = [
            (2, 1), (3, 1), (5, 1), (6, 1), (7, 1), (2, 4), (4, 4), (6, 4), (7, 4), # Recepção
            (9, 1), (11, 1), # Triagem
            (13, 1), (15, 1), # Coleta
            (17, 1), (19, 1), # ECG
            (1, 11), (3, 11), # Cons 1
            (5, 11), (7, 11), # Cons 2
            (13, 11), (15, 11), # Cons 3
            (17, 11), (19, 11), # Ultrassom
        ]
        for px, py in pontos_to:
            ax.plot(px, py, marker='o', markersize=7, color=C_TO, markeredgecolor='black')

        # Câmeras CFTV (triângulos verdes)
        cams = [(0.5, 0.5), (19.5, 0.5), (0.5, 11.5), (19.5, 11.5)]
        for cx, cy in cams:
            ax.plot(cx, cy, marker='^', markersize=8, color=C_CAM, markeredgecolor='black')

        # APs Wi-Fi (estrelas laranjas no teto do corredor)
        aps = [(5, 6.5), (15, 6.5)]
        for ax_p, ay_p in aps:
            ax.plot(ax_p, ay_p, marker='*', markersize=14, color=C_AP, markeredgecolor='black')

    else:
        titulo = "PLANTILHA BAIXA - 1º PAVIMENTO (ÁREA: 240 m²)\nPROJETO DE CABEAMENTO ESTRUTURADO - CLÍNICA CLINIRED"
        
        # Salas Inferiores (Y: 0 a 5.5)
        # Recepção Secundária (0 a 5)
        ax.add_patch(patches.Rectangle((0, 0), 5, 5.5, facecolor=C_ROOM, edgecolor=C_WALL, lw=1.5))
        ax.text(2.5, 2.75, "Recepção / Hall\n(2 TOs)", ha='center', va='center', fontsize=9, fontweight='bold')

        # Faturamento e Financeiro (5 a 11)
        ax.add_patch(patches.Rectangle((5, 0), 6, 5.5, facecolor=C_ROOM, edgecolor=C_WALL, lw=1.5))
        ax.text(8, 2.75, "Faturamento / Finan.\n(8 TOs)", ha='center', va='center', fontsize=9, fontweight='bold')

        # Suporte de TI (11 a 15)
        ax.add_patch(patches.Rectangle((11, 0), 4, 5.5, facecolor=C_ROOM, edgecolor=C_WALL, lw=1.5))
        ax.text(13, 2.75, "Suporte TI / Redes\n(4 TOs)", ha='center', va='center', fontsize=9, fontweight='bold')

        # Diretoria Clínica (15 a 20)
        ax.add_patch(patches.Rectangle((15, 0), 5, 5.5, facecolor=C_ROOM, edgecolor=C_WALL, lw=1.5))
        ax.text(17.5, 2.75, "Diretoria Clínica\n(4 TOs)", ha='center', va='center', fontsize=9, fontweight='bold')

        # Salas Superiores (Y: 7.5 a 12)
        # Consultório 5 (0 a 4)
        ax.add_patch(patches.Rectangle((0, 7.5), 4, 4.5, facecolor=C_ROOM, edgecolor=C_WALL, lw=1.5))
        ax.text(2, 9.75, "Consultório 05\n(2 TOs)", ha='center', va='center', fontsize=9, fontweight='bold')

        # Consultório 6 (4 a 8)
        ax.add_patch(patches.Rectangle((4, 7.5), 4, 4.5, facecolor=C_ROOM, edgecolor=C_WALL, lw=1.5))
        ax.text(6, 9.75, "Consultório 06\n(2 TOs)", ha='center', va='center', fontsize=9, fontweight='bold')

        # Sala de Telecomunicações (TR / IDF) (8 a 11.5)
        ax.add_patch(patches.Rectangle((8, 7.5), 3.5, 4.5, facecolor='#d4e6f1', edgecolor='#1b4f72', lw=2.2))
        ax.text(9.75, 10.3, "SALA TR / IDF\n(Rack 24U - FD)", ha='center', va='center', fontsize=9, fontweight='bold', color='#154360')
        # Rack 24U
        ax.add_patch(patches.Rectangle((8.7, 8.3), 1.0, 1.0, facecolor=C_RACK, edgecolor='black', lw=1.5))
        ax.text(9.2, 8.8, "RACK\n24U", ha='center', va='center', color='white', fontsize=7, fontweight='bold')

        # Shaft Vertical (11.5 a 12.5)
        ax.add_patch(patches.Rectangle((11.5, 7.5), 1.0, 2.0, facecolor=C_SHAFT, edgecolor='black', hatch='//', lw=1.5))
        ax.text(12.0, 8.5, "SHAFT\nVERT.", ha='center', va='center', color='white', fontsize=6, fontweight='bold')

        # Consultório 7 (12.5 a 16)
        ax.add_patch(patches.Rectangle((12.5, 7.5), 3.5, 4.5, facecolor=C_ROOM, edgecolor=C_WALL, lw=1.5))
        ax.text(14.25, 9.75, "Consultório 07\n(2 TOs)", ha='center', va='center', fontsize=9, fontweight='bold')

        # Sala de Reuniões / Telemedicina (16 a 20)
        ax.add_patch(patches.Rectangle((16, 7.5), 4, 4.5, facecolor=C_ROOM, edgecolor=C_WALL, lw=1.5))
        ax.text(18, 9.75, "Reunião / Telemed.\n(4 TOs)", ha='center', va='center', fontsize=9, fontweight='bold')

        # Eletrocalha Principal no Corredor (Y = 6.5)
        ax.plot([0.5, 19.5], [6.5, 6.5], color=C_TRAY, lw=4.5, solid_capstyle='round')
        # Ramal para a Sala TR
        ax.plot([9.2, 9.2], [6.5, 8.3], color=C_TRAY, lw=4.0)
        for dx in [2, 6, 8, 13, 17.5]:
            ax.plot([dx, dx], [5.5, 6.5], color=C_TRAY, lw=1.8, ls='--')
            if dx not in [8]:
                ax.plot([dx, dx], [6.5, 7.5], color=C_TRAY, lw=1.8, ls='--')

        # Pontos de Rede TO
        pontos_to = [
            (2, 1), (3, 1), # Recepção 1º
            (6, 1), (7, 1), (8, 1), (9, 1), (6, 3), (7, 3), (8, 3), (9, 3), # Faturamento
            (12, 1), (14, 1), (12, 3), (14, 3), # TI
            (16, 1), (17, 1), (18, 1), (19, 1), # Diretoria
            (1, 11), (3, 11), # Cons 5
            (5, 11), (7, 11), # Cons 6
            (13, 11), (15, 11), # Cons 7
            (17, 11), (18, 11), (17, 9), (18, 9), # Reuniões
        ]
        for px, py in pontos_to:
            ax.plot(px, py, marker='o', markersize=7, color=C_TO, markeredgecolor='black')

        cams = [(0.5, 0.5), (19.5, 0.5), (0.5, 11.5), (19.5, 11.5)]
        for cx, cy in cams:
            ax.plot(cx, cy, marker='^', markersize=8, color=C_CAM, markeredgecolor='black')

        aps = [(5, 6.5), (15, 6.5)]
        for ax_p, ay_p in aps:
            ax.plot(ax_p, ay_p, marker='*', markersize=14, color=C_AP, markeredgecolor='black')

    # Cotas dimensionais
    ax.annotate('', xy=(0, -0.6), xytext=(20, -0.6), arrowprops=dict(arrowstyle='<->', color='black', lw=1.2))
    ax.text(10, -0.95, "20,00 metros (Comprimento Total)", ha='center', va='top', fontsize=10, fontweight='bold')

    ax.annotate('', xy=(-0.6, 0), xytext=(-0.6, 12), arrowprops=dict(arrowstyle='<->', color='black', lw=1.2))
    ax.text(-0.95, 6, "12,00 m (Largura)", ha='center', va='bottom', rotation=90, fontsize=10, fontweight='bold')

    # Título do Projeto
    ax.text(10, 13.0, titulo, ha='center', va='center', fontsize=12, fontweight='bold', color='#1a252f')

    # Legenda formal de engenharia
    leg_x = 0.5
    leg_y = -1.6
    leg_items = [
        (patches.Rectangle((0,0),1,1, facecolor=C_TRAY), "Eletrocalha Perfurada 100x50mm"),
        (plt.Line2D([0],[0], marker='o', color='w', markerfacecolor=C_TO, markersize=8, markeredgecolor='black'), "Tomada RJ-45 Cat6 (TO)"),
        (patches.Rectangle((0,0),1,1, facecolor=C_RACK), "Rack de Telecomunicações"),
        (patches.Rectangle((0,0),1,1, facecolor=C_SHAFT, hatch='//'), "Shaft Vertical (Prumada)"),
        (plt.Line2D([0],[0], marker='^', color='w', markerfacecolor=C_CAM, markersize=9, markeredgecolor='black'), "Câmera CFTV IP PoE"),
        (plt.Line2D([0],[0], marker='*', color='w', markerfacecolor=C_AP, markersize=12, markeredgecolor='black'), "Access Point Wi-Fi 6")
    ]
    ax.legend([item[0] for item in leg_items], [item[1] for item in leg_items], 
              loc='lower center', bbox_to_anchor=(0.5, -0.15), ncol=3, frameon=True, fontsize=9)

    plt.tight_layout()
    out_path = os.path.join(FIG_DIR, f'planta_baixa_{pavimento}.png')
    plt.savefig(out_path, bbox_inches='tight')
    plt.close()
    print(f'Planta {pavimento} gerada com sucesso em: {out_path}')

def desenhar_diagrama_hierarquia():
    fig, ax = plt.subplots(figsize=(14, 8), dpi=300)
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 10)
    ax.axis('off')

    # Título
    ax.text(7, 9.5, "TOPOLOGIA ESTRELA HIERÁRQUICA E SUBSISTEMAS (NBR 14565:2025)", 
            ha='center', va='center', fontsize=13, fontweight='bold', color='#2c3e50')

    # 1. Entrada de Facilidades (EF)
    ax.add_patch(patches.FancyBboxPatch((0.5, 6.8), 3.0, 1.8, boxstyle="round,pad=0.2", fc="#fbeee6", ec="#d35400", lw=2))
    ax.text(2.0, 7.9, "ENTRADA DE FACILIDADES (EF)", ha='center', va='center', fontsize=8, fontweight='bold', color="#a04000")
    ax.text(2.0, 7.3, "• Link Primário Óptico (ISP 1)\n• Link Backup Óptico (ISP 2)\n• Protetores de Surto (DPS)", ha='center', va='center', fontsize=7)

    # 2. Sala de Equipamentos (ER / MDF - Térreo)
    ax.add_patch(patches.FancyBboxPatch((4.5, 5.5), 4.5, 3.5, boxstyle="round,pad=0.2", fc="#ebf5fb", ec="#2980b9", lw=2.5))
    ax.text(6.75, 8.6, "SALA ER / MDF (TÉRREO) - DISTRIBUIDOR BD / MC", ha='center', va='center', fontsize=9, fontweight='bold', color="#1b4f72")
    ax.text(6.75, 7.4, "• Rack 19\" Fechado 42U\n• Core Switch L3 Gigabit / 10G\n• Servidores de Prontuário (PEP) e DICOM\n• Patch Panels Cat6 (Térreo)\n• Distribuidor Interno Óptico (DIO)\n• Nobreak Senoidal 3,0 kVA", ha='center', va='center', fontsize=7.5)

    # 3. Sala de Telecomunicações (TR / IDF - 1º Andar)
    ax.add_patch(patches.FancyBboxPatch((10.0, 5.5), 3.5, 3.5, boxstyle="round,pad=0.2", fc="#eafaf1", ec="#27ae60", lw=2.5))
    ax.text(11.75, 8.6, "SALA TR / IDF (1º ANDAR)\nDISTRIBUIDOR DE PISO (FD)", ha='center', va='center', fontsize=9, fontweight='bold', color="#196f3d")
    ax.text(11.75, 7.4, "• Rack 19\" Fechado 24U\n• Switch de Distribuição PoE+\n• Patch Panels Cat6 (1º Piso)\n• DIO Óptico de Andar\n• Nobreak Senoidal 1,5 kVA", ha='center', va='center', fontsize=7.5)

    # Conexões EF -> ER
    ax.annotate('', xy=(4.5, 7.5), xytext=(3.5, 7.5), arrowprops=dict(arrowstyle="->", lw=2.5, color="#d35400"))
    ax.text(4.0, 7.8, "Links WAN", ha='center', va='bottom', fontsize=7, fontweight='bold', color="#d35400")

    # Conexão Backbone Vertical (ER <-> TR)
    ax.annotate('', xy=(10.0, 7.5), xytext=(9.0, 7.5), arrowprops=dict(arrowstyle="<->", lw=3.0, color="#8e44ad"))
    ax.text(9.5, 7.8, "BACKBONE VERTICAL\n• Fibra OM3 6 Fibras (10G)\n• 4x Cat6A Redundante", ha='center', va='bottom', fontsize=7.5, fontweight='bold', color="#6c3483")

    # 4. Cabeamento Horizontal Térreo
    ax.add_patch(patches.FancyBboxPatch((4.5, 1.2), 4.5, 2.8, boxstyle="round,pad=0.2", fc="#fdfefe", ec="#7f8c8d", lw=1.5))
    ax.text(6.75, 3.6, "ÁREAS DE TRABALHO - TÉRREO (33 PONTOS)", ha='center', va='center', fontsize=8.5, fontweight='bold')
    ax.text(6.75, 2.4, "• Recepção e Triagem (11 TOs)\n• Consultórios 1 a 4 (8 TOs)\n• Exames USG, ECG e Coleta (6 TOs)\n• Câmeras CFTV IP e APs Wi-Fi (6 TOs)\n• Gerência ER (2 TOs)\n[Cabo Cat6 U/UTP LSZH <= 35m]", ha='center', va='center', fontsize=7.5)
    ax.annotate('', xy=(6.75, 4.0), xytext=(6.75, 5.5), arrowprops=dict(arrowstyle="<->", lw=2.0, color="#2980b9"))
    ax.text(7.2, 4.75, "Cab. Horizontal", ha='left', va='center', fontsize=7, color="#2980b9")

    # 5. Cabeamento Horizontal 1º Andar
    ax.add_patch(patches.FancyBboxPatch((10.0, 1.2), 3.5, 2.8, boxstyle="round,pad=0.2", fc="#fdfefe", ec="#7f8c8d", lw=1.5))
    ax.text(11.75, 3.6, "ÁREAS DE TRABALHO - 1º ANDAR (36 PONTOS)", ha='center', va='center', fontsize=8.5, fontweight='bold')
    ax.text(11.75, 2.4, "• Consultórios 5 a 8 (8 TOs)\n• Faturamento e Financeiro (8 TOs)\n• TI, Diretoria e Reunião (12 TOs)\n• Câmeras CFTV e APs Wi-Fi (6 TOs)\n• Recepção e Gerência TR (2 TOs)\n[Cabo Cat6 U/UTP LSZH <= 39m]", ha='center', va='center', fontsize=7.5)
    ax.annotate('', xy=(11.75, 4.0), xytext=(11.75, 5.5), arrowprops=dict(arrowstyle="<->", lw=2.0, color="#27ae60"))
    ax.text(12.2, 4.75, "Cab. Horizontal", ha='left', va='center', fontsize=7, color="#27ae60")

    plt.tight_layout()
    out_path = os.path.join(FIG_DIR, 'diagrama_hierarquia.png')
    plt.savefig(out_path, bbox_inches='tight')
    plt.close()
    print(f'Diagrama de hierarquia gerado em: {out_path}')

def gerar_arquivo_ifc():
    """Gera um arquivo padronizado aberto IFC4 ISO 16739 compatível com Autodesk Viewer"""
    ifc_path = os.path.join(BIM_DIR, 'clinica_cabeamento.ifc')
    
    conteudo_ifc = """ISO-10303-21;
HEADER;
FILE_DESCRIPTION(('Projeto de Cabeamento Estruturado - Clinica CliniRede','NBR 14565:2025','NBR 16415:2021'),'2;1');
FILE_NAME('clinica_cabeamento.ifc','2026-11-28T16:00:00',('Equipe 10 - Ronaldy Lima Franca, Lua Coimbra Santiago Saunders, Felipe Augusto Sousa de Almada'),('UFMA - Engenharia da Computacao'),'Python IFC Generator','Antigravity BIM Suite','Prof. Claudio Aroucha');
FILE_SCHEMA(('IFC4'));
ENDSEC;

DATA;
#1=IFCPERSON('UFMA-E10','Lima, Ronaldy','Ronaldy',$,$,$,$,$);
#2=IFCORGANIZATION('UFMA','Universidade Federal do Maranhao - Eng. Computacao',$,$,$);
#3=IFCPERSONANDORGANIZATION(#1,#2,$);
#4=IFCAPPLICATION(#2,'2026.2','CliniRede BIM Engine','CRB-01');
#5=IFCOWNERHISTORY(#3,#4,$,.ADDED.,1764345600,$,$,1764345600);

/* Unidades e Referencias */
#10=IFCSIUNIT(*,.LENGTHUNIT.,$,.METRE.);
#11=IFCSIUNIT(*,.AREAUNIT.,$,.SQUARE_METRE.);
#12=IFCSIUNIT(*,.VOLUMEUNIT.,$,.CUBIC_METRE.);
#13=IFCUNITASSIGNMENT((#10,#11,#12));
#14=IFCPROJECT('2F9P0s$wz5e8OQh1K3uA8z',#5,'Projeto_Cabeamento_CliniRede','Infraestrutura de Telecomunicacoes e Eletrocalhas',$,$,$,(#15),#13);
#15=IFCGEOMETRICREPRESENTATIONCONTEXT($,'Model',3,1.0E-05,#16,$);
#16=IFCAXIS2PLACEMENT3D(#17,$,$);
#17=IFCCARTESIANPOINT((0.,0.,0.));

/* Sitio e Edificacao */
#20=IFCSITE('3xM0mD$8b7iQ1Xz2W4uB9y',#5,'Terreno_CliniRede','Lote Comercial Sao Luis MA',$,#21,$,$,.ELEMENT.,(0,0,0),(0,0,0),0.,$,$);
#21=IFCLOCALPLACEMENT($,#16);
#22=IFCBUILDING('1aB2cD3eF4gH5iJ6kL7mN8',#5,'Edificio_Clinica_CliniRede','Edificacao Comercial de 2 Pavimentos',$,#23,$,$,.ELEMENT.,$,$,$);
#23=IFCLOCALPLACEMENT(#21,#16);

/* Pavimento Terreo (Z = 0.0m) */
#30=IFCBUILDINGSTOREY('0a1b2c3d4e5f6g7h8i9j0k',#5,'Pavimento_Terreo','Piso Terreo - Consultorios e ER',$,#31,$,$,.ELEMENT.,0.0);
#31=IFCLOCALPLACEMENT(#23,#16);

/* Pavimento 1o Andar (Z = 3.5m) */
#40=IFCBUILDINGSTOREY('1k0j9i8h7g6f5e4d3c2b1a',#5,'Pavimento_1_Andar','1o Pavimento - Administracao e TR',$,#41,$,$,.ELEMENT.,3.5);
#41=IFCLOCALPLACEMENT(#23,#42);
#42=IFCAXIS2PLACEMENT3D(#43,$,$);
#43=IFCCARTESIANPOINT((0.,0.,3.5));

/* Elementos de Infraestrutura de Telecomunicacoes (BIM MEP) */
/* 1. Eletrocalha Principal Terreo (100x50mm no entreforro Z=3.0m) */
#50=IFCCABLECARRIERSEGMENT('2CABLETRAY001TERREO',#5,'Eletrocalha_Corredor_Terreo','Eletrocalha Perfurada Galvanizada 100x50mm NBR 16415',$,#51,#53,$);
#51=IFCLOCALPLACEMENT(#31,#52);
#52=IFCAXIS2PLACEMENT3D(#54,$,$);
#54=IFCCARTESIANPOINT((0.5,6.5,3.0));
#53=IFCPRODUCTDEFINITIONSHAPE($,$,(#55));
#55=IFCSHAPEREPRESENTATION(#15,'Body','SweptSolid',(#56));
#56=IFCEXTRUDEDAREASOLID(#57,#16,#58,19.0);
#57=IFCRECTANGLEPROFILEDEF(.AREA.,'Perfil_100x50',$,0.10,0.05);
#58=IFCDIRECTION((1.,0.,0.));

/* 2. Eletrocalha Principal 1o Andar (100x50mm no entreforro Z=3.0m acima da laje) */
#60=IFCCABLECARRIERSEGMENT('2CABLETRAY002ANDAR1',#5,'Eletrocalha_Corredor_1Andar','Eletrocalha Perfurada Galvanizada 100x50mm NBR 16415',$,#61,#63,$);
#61=IFCLOCALPLACEMENT(#41,#62);
#62=IFCAXIS2PLACEMENT3D(#64,$,$);
#64=IFCCARTESIANPOINT((0.5,6.5,3.0));
#63=IFCPRODUCTDEFINITIONSHAPE($,$,(#65));
#65=IFCSHAPEREPRESENTATION(#15,'Body','SweptSolid',(#66));
#66=IFCEXTRUDEDAREASOLID(#57,#16,#58,19.0);

/* 3. Gabinete Rack 42U na Sala ER (Terreo X=9.2, Y=8.8, Z=0.0) */
#70=IFCELECTRICDISTRIBUTIONBOARD('3RACK42UER001MDF',#5,'Rack_Principal_42U_ER','Rack Fechado 19pol 42U x 800mm - Distribuidor BD/MC',$,#71,#73,$,.CONSUMERUNIT.);
#71=IFCLOCALPLACEMENT(#31,#72);
#72=IFCAXIS2PLACEMENT3D(#74,$,$);
#74=IFCCARTESIANPOINT((9.2,8.8,0.0));
#73=IFCPRODUCTDEFINITIONSHAPE($,$,(#75));
#75=IFCSHAPEREPRESENTATION(#15,'Body','SweptSolid',(#76));
#76=IFCEXTRUDEDAREASOLID(#77,#16,#78,2.0);
#77=IFCRECTANGLEPROFILEDEF(.AREA.,'Perfil_Rack_800x600',$,0.80,0.60);
#78=IFCDIRECTION((0.,0.,1.));

/* 4. Gabinete Rack 24U na Sala TR (1o Andar X=9.2, Y=8.8, Z=0.0) */
#80=IFCELECTRICDISTRIBUTIONBOARD('3RACK24UTR002IDF',#5,'Rack_Andar_24U_TR','Rack Fechado 19pol 24U x 600mm - Distribuidor FD',$,#81,#83,$,.CONSUMERUNIT.);
#81=IFCLOCALPLACEMENT(#41,#82);
#82=IFCAXIS2PLACEMENT3D(#84,$,$);
#84=IFCCARTESIANPOINT((9.2,8.8,0.0));
#83=IFCPRODUCTDEFINITIONSHAPE($,$,(#85));
#85=IFCSHAPEREPRESENTATION(#15,'Body','SweptSolid',(#86));
#86=IFCEXTRUDEDAREASOLID(#87,#16,#78,1.2);
#87=IFCRECTANGLEPROFILEDEF(.AREA.,'Perfil_Rack_600x600',$,0.60,0.60);
#78=IFCDIRECTION((0.,0.,1.));

/* 5. Shaft Vertical de Telecomunicacoes (Prumada X=12.0, Y=8.5) */
#90=IFCDUCTSEGMENT('4SHAFTVERT001PRUMADA',#5,'Shaft_Vertical_Telecom','Prumada Vertical com Selagem Firestop NBR 16415 Anexo C e D',$,#91,#93,$);
#91=IFCLOCALPLACEMENT(#23,#92);
#92=IFCAXIS2PLACEMENT3D(#94,$,$);
#94=IFCCARTESIANPOINT((12.0,8.5,0.0));
#93=IFCPRODUCTDEFINITIONSHAPE($,$,(#95));
#95=IFCSHAPEREPRESENTATION(#15,'Body','SweptSolid',(#96));
#96=IFCEXTRUDEDAREASOLID(#97,#16,#78,7.0);
#97=IFCRECTANGLEPROFILEDEF(.AREA.,'Perfil_Shaft_400x200',$,0.40,0.20);

/* Relacoes de Agregacao Espacial */
#100=IFCRELAGGREGATES('0$Rel1',#5,$,$,#14,(#20));
#101=IFCRELAGGREGATES('0$Rel2',#5,$,$,#20,(#22));
#102=IFCRELAGGREGATES('0$Rel3',#5,$,$,#22,(#30,#40));
#103=IFCRELCONTAINEDINSPATIALSTRUCTURE('0$RelContTerreo',#5,$,$,(#50,#70),#30);
#104=IFCRELCONTAINEDINSPATIALSTRUCTURE('0$RelContAndar1',#5,$,$,(#60,#80),#40);
#105=IFCRELCONTAINEDINSPATIALSTRUCTURE('0$RelContShaft',#5,$,$,(#90),#22);

ENDSEC;
END-ISO-10303-21;
"""
    with open(ifc_path, 'w', encoding='utf-8') as f:
        f.write(conteudo_ifc)
    print(f'Arquivo BIM IFC4 gerado com sucesso em: {ifc_path}')

if __name__ == '__main__':
    desenhar_planta('terreo')
    desenhar_planta('primeiro_andar')
    desenhar_diagrama_hierarquia()
    gerar_arquivo_ifc()
