# CliniRede — Projeto de Cabeamento Estruturado e Infraestrutura de Telecomunicações

[![UFMA](https://img.shields.io/badge/UFMA-Engenharia_da_Computa%C3%A7%C3%A3o-003366.svg)](https://ufma.br/)
[![Norma](https://img.shields.io/badge/ABNT-NBR_14565%3A2025-blue.svg)](documentos/markdowns/NBR14565-2025.md)
[![Norma](https://img.shields.io/badge/ABNT-NBR_16415%3A2021-green.svg)](documentos/markdowns/NBR16415-2021.md)
[![LaTeX](https://img.shields.io/badge/LaTeX-Overleaf_%2F_MiKTeX-008080.svg)](relatorio_latex/)
[![BIM](https://img.shields.io/badge/BIM-ISO_16739_(IFC4)-orange.svg)](bim/)

Projeto executivo de engenharia de telecomunicações e cabeamento estruturado para uma edificação comercial de médio porte: uma **clínica médica de consultas e exames diagnósticos ambulatoriais simples** (ECG, Ultrassonografia, análises clínicas laboratoriais rápidas).

---

## 🏛️ Contexto Institucional e Acadêmico

- **Instituição:** Universidade Federal do Maranhão (UFMA)
- **Centro:** Centro de Ciências Exatas e Tecnologia (CCET)
- **Curso:** Engenharia da Computação
- **Disciplina:** Redes de Computadores e Comunicação de Dados
- **Professor Orientador:** Msc. Cláudio Aroucha
- **Equipe 10:**
  - **Ronaldy Lima França**
  - **Luã Coimbra Santiago Saunders**
  - **Felipe Augusto Sousa de Almada**
- **Cronograma de Entrega:**
  - **06/12/2026:** Envio do relatório técnico em PDF via SIGAA.
  - **07/12/2026:** Apresentação oral e defesa do projeto (duração estrita de 15 minutos).

---

## 🏢 Características do Estudo de Caso

A **Clínica Médica CliniRede** possui uma área construída total de **480 m²** dividida em dois pavimentos simétricos (20,0 m de comprimento por 12,0 m de largura):

- **Pavimento Térreo (240 m²):** Recepção principal e triagem (11 pontos), Consultórios 1 a 4 (8 pontos), Salas de Exames USG, ECG e Coleta rápida (6 pontos), Câmeras CFTV IP e Wi-Fi (6 pontos), e a **Sala de Equipamentos Principal (ER / MDF)** com Rack 42U, servidores locais de prontuário eletrônico (PEP/DICOM), switch core e Entrada de Facilidades (EF). Total: **33 pontos**.
- **1º Pavimento (240 m²):** Consultórios 5 a 8 (8 pontos), Faturamento e Financeiro (8 pontos), TI, Diretoria e Sala de Reuniões/Telemedicina (12 pontos), Câmeras CFTV IP e Wi-Fi (6 pontos), e a **Sala de Telecomunicações de Andar (TR / IDF)** com Rack 24U. Total: **36 pontos**.
- **Total Geral da Edificação:** **69 Tomadas de Telecomunicações (TOs)** Cat6 conectorizadas em padrão T568A.

---

## 📐 Conformidade Estrita com as Normas ABNT

1. **ABNT NBR 14565:2025 (*Cabeamento estruturado para edifícios comerciais*):**
   - Topologia estrela hierárquica (Distribuidor BD/MC na ER $\leftrightarrow$ Distribuidor FD no TR $\leftrightarrow$ Tomadas TO nas Áreas de Trabalho);
   - Cabeamento horizontal em par trançado balanceado Categoria 6 U/UTP (100% cobre com capa retardante a chamas e livre de halogênios **LSZH**);
   - Limite físico de 90 m de enlace permanente respeitado com ampla margem (maior lance na clínica: 38,5 m);
   - Backbone vertical redundante: enlace primário óptico multimodo **OM3 com 6 fibras (10G)** + contingência em cobre **Cat6A F/UTP**;
   - Método de conexão cruzada (*cross-connect*) com patch panels para proteção dos switches.
2. **ABNT NBR 16415:2021 (*Caminhos e espaços para cabeamento estruturado*):**
   - Salas técnicas com controle ambiental 24/7 (18 °C a 24 °C), portas corta-fogo abrindo para fora e iluminação mínima de 500 lux;
   - Eletrocalhas perfuradas galvanizadas ($100 \times 50\text{ mm}$) suspensas no entreforro com **taxa de ocupação inicial de 20,35%**, inferior ao limite máximo normativo de 40% (Anexo B), garantindo quase 80% de capacidade livre para expansão;
   - Prumada vertical em shaft exclusivo de $400 \times 200\text{ mm}$ com sistema passivo de selagem corta-fogo (*firestopping* TRRF 120 min conforme Anexos C e D);
   - Separação mínima de 20 cm em relação à fiação elétrica de potência não blindada para mitigação de interferência eletromagnética (EMI).

---

## 💰 Resumo do Orçamento (BOM)

O orçamento contempla rigorosamente **materiais de primeira linha** (Furukawa, Legrand, APC/Schneider) e a **mão de obra especializada**, incluindo testes de certificação de rede com scanner de precisão (Fluke DSX) conforme exigido pela NBR 14565 Seção 7:

| Grupo de Custo | Valor (R$) | Participação (%) |
| :--- | :---: | :---: |
| 1. Cabos UTP Cat6 LSZH, Fibra OM3 e Cat6A | R$ 10.810,00 | 20,7% |
| 2. Conectividade Passiva (Keystones, Patch Panels, DIOs, Cordões) | R$ 7.886,00 | 15,1% |
| 3. Infraestrutura Metálica (Eletrocalhas, Suportes, Racks 42U/24U, Firestop) | R$ 12.175,00 | 23,3% |
| 4. Proteção Elétrica e Nobreaks Senoidais (3,0 kVA e 1,5 kVA) | R$ 6.900,00 | 13,2% |
| 5. Mão de Obra Especializada e **Certificação Fluke Networks ponto a ponto** | R$ 14.685,00 | 28,1% |
| **TOTAL GERAL DO INVESTIMENTO** | **R$ 52.266,00** | **100,0%** |

*Custo médio de investimento: **R$ 757,48 por ponto de rede 100% instalado, identificado e certificado com laudo técnico**.*

---

## 📂 Estrutura de Diretórios do Repositório

```text
projeto_redes/
├── relatorio_latex/           # Projeto completo do relatório acadêmico em LaTeX
│   ├── main.tex               # Arquivo principal (capa UFMA, sumário, listas)
│   ├── referencias.bib        # Base de dados bibliográfica no formato ABNT
│   ├── capitulos/             # Os 7 capítulos obrigatórios da ementa
│   │   ├── 01_contextualizacao.tex
│   │   ├── 02_elementos_funcionais.tex
│   │   ├── 03_interconexao_hierarquia.tex
│   │   ├── 04_localizacao_caminhos.tex
│   │   ├── 05_projeto_bim.tex
│   │   ├── 06_calculo_monetario.tex
│   │   └── 07_consideracoes_finais.tex
│   └── figuras/               # Plantas baixas 2D e diagramas de hierarquia em alta resolução
├── bim/                       # Modelagem paramétrica BIM aberta
│   ├── clinica_cabeamento.ifc # Arquivo IFC4 padrão internacional (ISO 16739)
│   └── README_VISUALIZACAO_BIM.md # Guia de visualização 3D no Autodesk Viewer
├── apresentacao/              # Materiais para a defesa oral de 15 minutos (07/12/2026)
│   ├── slides_apresentacao_15min.md # 13 slides completos e objetivos
│   └── roteiro_de_fala_equipe10.md  # Roteiro cronometrado minuto a minuto
├── orcamento/                 # Planilha detalhada de quantitativos e custos (BOM)
│   └── planilha_materiais_e_mao_de_obra.md
├── documentos/                # Documentação normativa e guias de suporte
│   ├── pdfs/                  # Normas ABNT NBR 14565, 16415 e edital da UFMA
│   └── markdowns/             # Transcrições das NBRs e guia do VS Code
├── scripts/                   # Scripts de geração de plantas e modelo BIM
│   └── gerar_plantas_e_bim.py
├── AGENTS.md                  # Diretrizes e contexto para agentes e desenvolvedores
└── README.md                  # Este documento
```

---

## 🛠️ Como Visualizar e Compilar o Relatório em LaTeX

- **No VS Code com Live Reload:**
  1. Instale a extensão **LaTeX Workshop** no VS Code.
  2. Certifique-se de que o MiKTeX está instalado (`winget install MiKTeX.MiKTeX`).
  3. Abra `relatorio_latex/main.tex` e pressione `Ctrl + Alt + V` para visualizar o PDF interativo ao lado.
- **No Overleaf (Nuvem):**
  Basta compactar a pasta `relatorio_latex` em `.zip` e fazer o upload no [Overleaf](https://www.overleaf.com/).

---

## 👓 Como Visualizar o Modelo BIM em 3D

1. Acesse o [Autodesk Viewer](https://viewer.autodesk.com/) (gratuito no navegador).
2. Faça o upload do arquivo `bim/clinica_cabeamento.ifc`.
3. Navegue pela edificação em 3D, aplique cortes e inspecione as eletrocalhas suspensas e os racks.
