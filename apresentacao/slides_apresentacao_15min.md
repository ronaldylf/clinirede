# Slides da Apresentação — Projeto CliniRede (15 Minutos)

**Universidade Federal do Maranhão (UFMA) — Engenharia da Computação**  
**Disciplina:** Redes de Computadores e Comunicação de Dados  
**Professor:** Msc. Cláudio Aroucha  
**Equipe 10:** Ronaldy Lima França, Luã Coimbra Santiago Saunders e Felipe Augusto Sousa de Almada  
**Data da Apresentação:** 07 de Dezembro de 2026  

---

## SLIDE 1: Capa Institucional
- **Título:** Projeto de Cabeamento Estruturado e Infraestrutura de Telecomunicações
- **Estudo de Caso:** Clínica Médica CliniRede (Edificação Comercial de Médio Porte)
- **Equipe 10:** Ronaldy Lima França | Luã Coimbra Santiago Saunders | Felipe Augusto Sousa de Almada
- **Orientador:** Prof. Msc. Cláudio Aroucha
- **Instituição:** Universidade Federal do Maranhão -- UFMA (2026.2)

---

## SLIDE 2: Contextualização do Estudo de Caso
- **A Edificação:**
  - Prédio comercial corporativo de **2 Pavimentos** (Térreo + 1º Andar).
  - **Área Total:** ~480 m² (240 m² por pavimento, 20m x 12m).
- **Atividade Comercial:** Clínica médica de consultas eletivas e exames diagnósticos simples (Ultrassom, ECG e Laboratório de Coleta Rápida).
- **Demandas Críticas de Rede:**
  - Prontuário Eletrônico do Paciente (PEP);
  - Tráfego de imagens médicas leves (DICOM);
  - Telefonia digital VoIP em todos os consultórios e guichês;
  - Câmeras de segurança CFTV IP alimentadas via PoE;
  - Rede Wi-Fi 6 corporativa e para visitantes com segregação lógica.

---

## SLIDE 3: Normas Técnicas Mandatórias
- **ABNT NBR 14565:2025:**
  - *Cabeamento estruturado para edifícios comerciais*;
  - Topologia estrela hierárquica;
  - Limite de 90 m de enlace permanente horizontal (+ 10 m de patch cords = 100 m máx);
  - Cabos Categoria 6 U/UTP com capa LSZH (baixa emissão de fumaça e livre de halogênios);
  - Padrão de pinagem unificado T568A.
- **ABNT NBR 16415:2021:**
  - *Caminhos e espaços para cabeamento estruturado*;
  - Salas técnicas com controle ambiental e portas corta-fogo;
  - Taxa de ocupação de eletrocalhas limitada a 40% inicial (Anexo B);
  - Shaft vertical exclusivo de telecomunicações com selagem *firestop* (Anexos C e D);
  - Afastamento mínimo de 20 cm da rede elétrica (imunidade a ruído EMI).

---

## SLIDE 4: Elementos Funcionais e Quantitativo de Pontos
- **Total Geral de Pontos de Rede:** **69 pontos RJ-45 Cat6**
  - **Pavimento Térreo (33 pontos):**
    - Recepção e Triagem: 11 pontos (atendentes + impressora);
    - Consultórios 1 a 4: 8 pontos (2 por consultório);
    - Exames (USG, ECG e Coleta): 6 pontos;
    - Câmeras CFTV IP e Wi-Fi: 6 pontos;
    - Sala ER: 2 pontos.
  - **1º Pavimento (36 pontos):**
    - Consultórios 5 a 8: 8 pontos;
    - Faturamento e Financeiro: 8 pontos (4 postos);
    - TI, Diretoria e Sala de Reuniões: 12 pontos;
    - Câmeras CFTV IP e Wi-Fi: 6 pontos;
    - Recepção 1º Andar e Sala TR: 2 pontos.
- **Conectores:** Keystone Jack Cat6 T568A banhados a ouro 50 $\mu$in.

---

## SLIDE 5: Interconexão e Hierarquia dos Subsistemas
- **Topologia Estrela Hierárquica:**
  - **Distribuidor de Edifício (BD / MC):** Localizado na Sala ER (Térreo).
  - **Distribuidor de Piso (FD):** Localizado na Sala TR (1º Andar).
- **Backbone Vertical Híbrido Redundante:**
  - **Link Principal:** Cabo óptico multimodo **OM3** com 6 fibras (10 Gbps a 300m) terminado em DIOs com conectores LC-Duplex;
  - **Link Secundário (Contingência):** 4 cabos de cobre Categoria 6A F/UTP (10 Gbps).
- **Método de Conexão:** Conexão Cruzada (*Cross-Connect*) via Patch Panels de 24 portas (preserva portas dos switches contra desgaste mecânico).

---

## SLIDE 6: Caminhos de Infraestrutura (NBR 16415)
- **Caminho Horizontal no Entreforro:**
  - Eletrocalhas perfuradas galvanizadas a fogo de $100 \times 50\text{ mm}$;
  - Suspensões roscadas a cada 1,5 m de vão;
  - Derivações para consultórios em eletrodutos PEAD 1" embutidos em drywall.
- **Cálculo da Taxa de Ocupação (NBR 16415 Anexo B):**
  - Área do cabo Cat6 ($\varnothing 6,0\text{ mm}$): $A_{ec} = 28,27\text{ mm}^2$;
  - Trecho mais carregado (36 cabos no 1º andar): $A_{total} = 1.017,72\text{ mm}^2$;
  - Seção útil da eletrocalha: $100\times 50 = 5.000\text{ mm}^2$;
  - **Taxa de Ocupação Real:** **20,35%** (muito abaixo do teto de 40%);
  - **Folga de Expansão Residual:** **79,6%** de capacidade livre!

---

## SLIDE 7: Salas Técnicas e Prumada Vertical (Shaft)
- **Sala de Equipamentos (ER / MDF - Térreo):**
  - Área: 6,0 m² ($3,0 \times 2,0\text{ m}$);
  - Rack 19" Fechado 42U x 800mm ventilado;
  - Nobreak Senoidal Online 3,0 kVA (autonomia de 45 min);
  - Ar-condicionado 24/7 (18°C a 24°C) e porta corta-fogo abrindo para fora.
- **Sala de Telecomunicações (TR / IDF - 1º Andar):**
  - Área: 4,0 m² ($2,0 \times 2,0\text{ m}$);
  - Rack 19" Fechado 24U x 600mm;
  - Nobreak Senoidal 1,5 kVA.
- **Shaft e Selagem Corta-Fogo (*Firestop*):**
  - Prumada vertical de $400 \times 200\text{ mm}$;
  - Selagem intumescente na laje com TRRF de 120 minutos (Anexo D da NBR 16415).

---

## SLIDE 8: Projeto BIM e Plantas Baixas
- **Metodologia BIM (Building Information Modeling):**
  - Integração da disciplina de telecomunicações (MEP) com arquitetura;
  - Detecção prévia de interferências físicas (*clash detection*);
  - Extração automatizada e fidedigna de quantitativos de materiais.
- **Entregáveis Gráficos:**
  - Planta baixa do Pavimento Térreo (rotas, tomadas, ER e shaft);
  - Planta baixa do 1º Pavimento (rotas, tomadas, TR e shaft);
  - Modelo paramétrico aberto **IFC4 (ISO 16739)** em `bim/clinica_cabeamento.ifc` visualizável gratuitamente no **Autodesk Viewer**.

---

## SLIDE 9: Orçamento de Materiais e Equipamentos
- **1. Cabos e Fibras Ópticas:** R$ 10.810,00 (8 caixas Cat6 LSZH Furukawa + cabo OM3 + Cat6A);
- **2. Conectividade Passiva:** R$ 7.886,00 (Keystones, espelhos, 4x Patch Panels 24P, cordões, DIOs);
- **3. Infraestrutura Metálica e Racks:** R$ 12.175,00 (Eletrocalhas 100x50, suportes, racks 42U e 24U, PDUs, selagem *firestop*);
- **4. Proteção Elétrica e Nobreaks:** R$ 6.900,00 (UPS senoidal 3kVA + UPS 1.5kVA);
- **Subtotal Materiais:** **R$ 37.581,00** (71,9% do investimento).

---

## SLIDE 10: Orçamento de Mão de Obra e Certificação Fluke
- **Mão de Obra Especializada:**
  - Montagem de eletrocalhas e shaft: R$ 2.025,00;
  - Lançamento de cabos UTP e óptico: R$ 2.415,00;
  - Conectorização de tomadas fêmea (WA): R$ 1.380,00;
  - Conectorização de patch panels nos racks: R$ 1.035,00;
  - Fusão óptica de precisão em DIOs: R$ 960,00;
  - Montagem e organização dos racks: R$ 1.300,00;
  - **Certificação de Rede Fluke Networks DSX (NBR 14565 Seção 7):** R$ 2.070,00 (R$ 30,00/ponto com laudo técnico formal);
  - Coordenação de engenharia e ART (CREA-MA): R$ 3.500,00;
- **Subtotal Mão de Obra:** **R$ 14.685,00** (28,1% do investimento).

---

## SLIDE 11: Consolidação Financeira
- **Materiais e Equipamentos:** R$ 37.581,00 (71,9%)
- **Mão de Obra e Certificação:** R$ 14.685,00 (28,1%)
- **INVESTIMENTO TOTAL DO PROJETO:** **R$ 52.266,00**
- **Custo Médio por Ponto:** **R$ 757,48** (completamente instalado, identificado e certificado com laudo técnico).
- *Excelente viabilidade técnica e financeira para uma clínica médica de médio porte.*

---

## SLIDE 12: Considerações Finais
- **100% em Conformidade Normativa:** ABNT NBR 14565:2025 e ABNT NBR 16415:2021;
- **Alta Disponibilidade e Segurança:**
  - Cabos LSZH contra asfixia por fumaça tóxica;
  - Selagem corta-fogo entre pavimentos;
  - Nobreaks senoidais com 45 minutos de autonomia.
- **Escalabilidade Garantida:**
  - Ocupação de eletrocalha em 20,35% (folga de quase 80%);
  - 28% de portas sobressalentes nos patch panels;
  - Backbone óptico OM3 preparado para upgrades a 25G/40G.
- **Vida Útil Projetada:** Superior a 15 anos.

---

## SLIDE 13: Referências Bibliográficas (ABNT)
- ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. **ABNT NBR 14565:2025**: Cabeamento estruturado para edifícios comerciais. Rio de Janeiro: ABNT, 2025.
- ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. **ABNT NBR 16415:2021**: Caminhos e espaços para cabeamento estruturado. Rio de Janeiro: ABNT, 2021.
- TANENBAUM, A. S.; FEAMSTER, N.; WETHERALL, D. J. **Redes de Computadores**. 6. ed. São Paulo: Pearson, 2021.
- KUROSE, J. F.; ROSS, K. W. **Redes de Computadores e a Internet: Uma Abordagem Top-Down**. 8. ed. São Paulo: Pearson, 2021.
- FURUKAWA ELECTRIC LATAM. **Guia de Soluções de Cabeamento Estruturado para Saúde**. Curitiba: Furukawa, 2024.
