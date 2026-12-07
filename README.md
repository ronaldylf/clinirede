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

A **Clínica Médica CliniRede** (estudo de caso hipotético) tem **480 m²** em dois pavimentos de 20,0 m × 12,0 m, com pé-direito de 3,50 m e corredor central:

- **Térreo (33 pontos):** recepção e triagem (11), consultórios 01 a 04 (8), USG, ECG e coleta (6), Sala de Equipamentos (2), 4 câmeras CFTV e 2 APs Wi-Fi. A **Sala de Equipamentos (ER)** abriga o rack 42U com o **BD + FD do térreo**, servidores PEP/PACS e a entrada de facilidades.
- **1º andar (36 pontos):** espera (2), consultórios 05 a 08 (8), faturamento (8), TI (4), diretoria (4), reuniões/telemedicina (4), 4 câmeras e 2 APs. A **Sala de Telecomunicações (TR)** abriga o rack 24U com o **FD**.
- **Total:** **69 pontos** Cat6, terminação T568A, identificação `Pavimento-Painel-Porta` (ex.: `T-PP1-05`).

---

## 📐 Conformidade com as Normas ABNT

1. **ABNT NBR 14565:2025**
   - Hierarquia BD → FD → TO (5.4), com FD do térreo combinado ao BD na ER (5.6.7);
   - Mínimo de 2 TOs por área de trabalho (5.6.5.1) e identificação permanente;
   - Cat6 U/UTP (Classe E) com capa LSZH (decisão de projeto; classificação de chama conforme NBR 14705);
   - Maior enlace permanente: **26,2 m** (limite de 90 m, 8.2.2.3); todos os 69 enlaces calculados no Apêndice A;
   - Backbone: 6 fibras OM3 (10GBASE-SR) + 4 cabos Cat6A de contingência;
   - **Interconexão** nos distribuidores (5.4.3); T568A uniforme (10.7.1).
2. **ABNT NBR 16415:2021**
   - ER e TR com 3,50 × 4,50 m, **porta de 1,00 × 2,10 m** (5.1.3), 3,35 m livres, 500/200 lx, piso antiestático, climatização dedicada, áreas livres ≥ 0,90 m ao redor dos racks (5.11.4.2);
   - Eletrocalha 100 × 50 mm com **ocupação de 20,35%** no trecho mais carregado (limite de 40%, Anexo B); eletrodutos de 25 mm com até 4 cabos (limite de 6);
   - **Dois shafts de 200 × 600 mm** (Tabela C.1) dentro das salas técnicas, com selagem corta-fogo (Anexo D);
   - Separação de 200 mm da energia e equipotencialização conforme NBR 17040.

---

## 💰 Resumo do Orçamento

| Grupo de custo | Valor (R$) | Participação |
| :--- | ---: | ---: |
| 1. Cabos | 13.446,83 | 14,2% |
| 2. Conectividade passiva e cordões | 12.815,90 | 13,5% |
| 3. Caminhos, racks e selagem | 12.924,84 | 13,6% |
| 4. Energia ininterrupta | 8.387,63 | 8,8% |
| 5. Equipamentos ativos | 31.055,62 | 32,7% |
| 6. Mão de obra, configuração, certificação e documentação | 16.340,00 | 17,2% |
| **TOTAL** | **94.970,82** | **100,0%** |

*Cerca de **R$ 1.376,39 por ponto** com a rede funcionando (switches PoE+ 10G, firewall, APs Wi-Fi 6, câmeras e NVR incluídos). Só a infraestrutura passiva com os serviços de cabeamento: R$ 890,08 por ponto. 71,3% do valor tem fonte identificada (lojas nacionais e SINAPI 97238, consultados entre 03 e 06/12/2026); o restante é estimativa. Equipamentos terminais, servidores, licenças e obras civis estão fora do escopo.*

---

## 📂 Estrutura de Diretórios do Repositório

```text
projeto_redes/
├── relatorio_latex/           # Projeto completo do relatório acadêmico em LaTeX
│   ├── main.tex               # Arquivo principal (capa UFMA, sumário, listas)
│   ├── referencias.bib        # Base de dados bibliográfica no formato ABNT
│   ├── capitulos/             # Os 7 capítulos obrigatórios + apêndice de enlaces (gerado)
│   │   ├── 01_contextualizacao.tex
│   │   ├── 02_elementos_funcionais.tex
│   │   ├── 03_interconexao_hierarquia.tex
│   │   ├── 04_localizacao_caminhos.tex
│   │   ├── 05_projeto_bim.tex
│   │   ├── 06_calculo_monetario.tex
│   │   └── 07_consideracoes_finais.tex
│   └── figuras/               # Plantas, diagrama, corte da prumada e vista 3D (geradas pelo script)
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
├── scripts/                   # Geração do modelo BIM, figuras e tabela de enlaces
│   ├── gerar_plantas_e_bim.py
│   └── metricas_projeto.json  # Métricas usadas no relatório (gerado)
├── AGENTS.md                  # Diretrizes e contexto para agentes e desenvolvedores
└── README.md                  # Este documento
```

---

## 🛠️ Como Visualizar e Compilar o Relatório em LaTeX

- **No VS Code com Live Reload:**
  1. Instale a extensão **LaTeX Workshop** no VS Code.
  2. Certifique-se de que o MiKTeX está instalado (`winget install MiKTeX.MiKTeX`). O relatório usa o pacote **abnTeX2** (citações ABNT) e compila com `latexmk -pdf main.tex` (pdflatex + bibtex).
  3. Abra `relatorio_latex/main.tex` e pressione `Ctrl + Alt + V` para visualizar o PDF interativo ao lado.
- **No Overleaf (Nuvem):**
  Basta compactar a pasta `relatorio_latex` em `.zip` e fazer o upload no [Overleaf](https://www.overleaf.com/).

---

## 👓 Como Visualizar o Modelo BIM em 3D

1. Acesse o [Autodesk Viewer](https://viewer.autodesk.com/) (gratuito no navegador).
2. Faça o upload do arquivo `bim/clinica_cabeamento.ifc`.
3. Navegue pela edificação em 3D, aplique cortes e inspecione as eletrocalhas suspensas e os racks.

Para regenerar o modelo IFC, as figuras e o Apêndice A após qualquer alteração de leiaute:

```bash
pip install ifcopenshell matplotlib numpy
python3 scripts/gerar_plantas_e_bim.py
```
