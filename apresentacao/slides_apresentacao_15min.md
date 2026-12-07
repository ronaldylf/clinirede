# Slides da Apresentação — Projeto CliniRede (15 Minutos)

**Universidade Federal do Maranhão (UFMA) — Engenharia da Computação**  
**Disciplina:** Redes de Computadores e Comunicação de Dados  
**Professor:** Msc. Cláudio Aroucha  
**Equipe 10:** Ronaldy Lima França, Luã Coimbra Santiago Saunders e Felipe Augusto Sousa de Almada  
**Data da Apresentação:** 07 de Dezembro de 2026  

---

## SLIDE 1: Capa
- **Título:** Projeto de Cabeamento Estruturado — Clínica Médica CliniRede
- **Equipe 10:** Ronaldy Lima França | Luã Coimbra Santiago Saunders | Felipe Augusto Sousa de Almada
- **Professor:** Msc. Cláudio Aroucha — UFMA, 2026.2

---

## SLIDE 2: Contextualização do Estudo de Caso
- Edificação comercial hipotética de **2 pavimentos**, 20 m × 12 m → **240 m² por pavimento, 480 m² no total**.
- Pé-direito de 3,50 m, forro a 2,70 m, corredor central de 2,0 m com escada e eletrocalha.
- Clínica ambulatorial: consultórios de 8 especialidades, USG, ECG e coleta.
- Serviços: PEP e PACS/DICOM (LGPD), VoIP, CFTV IP PoE **só em áreas comuns**, Wi-Fi 6 clínico e de visitantes.

---

## SLIDE 3: Normas de Referência
- **ABNT NBR 14565:2025** — elementos funcionais (5.2), hierarquia (5.4), interconexão/conexão cruzada (5.4.3), mínimo de 2 TOs por área de trabalho (5.6.5.1), 90 m de cabo horizontal (8.2.2.3), T568A/T568B (10.7.1).
- **ABNT NBR 16415:2021** — salas que contêm distribuidores (5.1.3, 5.5, 5.11), ocupação de 40% (Anexo B), shafts (Anexo C, Tabela C.1), corta-fogo (Anexo D), separação de energia (6.1).
- Complementares: NBR 14705 (comportamento frente à chama), NBR 17040 (equipotencialização), NBR 5410.

---

## SLIDE 4: Pontos de Telecomunicações
- **69 pontos Cat6** — 33 no térreo e 36 no 1º andar.
  - Térreo: recepção e triagem 11, consultórios 01–04 = 8, USG/ECG/coleta 6, ER 2, 4 câmeras, 2 APs.
  - 1º andar: espera 2, consultórios 05–08 = 8, faturamento 8, TI 4, diretoria 4, reuniões 4, 4 câmeras, 2 APs.
- 2 TOs por posto de trabalho; câmeras e APs com TO individual.
- Identificação permanente `Pavimento-Painel-Porta` (ex.: `T-PP1-05`) na TO e no patch panel.

---

## SLIDE 5: Hierarquia e Interconexão
- **BD + FD do térreo** combinados no rack 42U da Sala de Equipamentos (permitido pela NBR 14565, 5.6.7).
- **FD do 1º andar** no rack 24U da Sala de Telecomunicações.
- **Backbone de edifício** pelo shaft SH-A (~19 m): 6 fibras OM3 (10GBASE-SR) + 4 cabos Cat6A F/UTP de contingência.
- **Modelo de conexão: interconexão** (NBR 14565, 5.4.3) — cabo permanente no patch panel → patch cord de 1,5 m → switch. Com 33/36 pontos por rack, a conexão cruzada só acrescentaria painéis sem ganho.
- Terminação **T568A** em todas as TOs e patch panels (a norma reconhece A e B; padronizamos A).

---

## SLIDE 6: Caminhos e Ocupação (NBR 16415, Anexo B)
- Eletrocalha perfurada 100 × 50 mm no entreforro (h = 3,00 m), ~39 m nos dois andares; derivações em eletroduto de 25 mm.
- Fórmula da norma: Q_mc = 0,4 × A_ie / A_ec = 0,4 × 5.000 / 28,27 ≈ **70 cabos** de 6,0 mm.
- Trecho mais carregado (ramal da TR, 36 cabos): **20,35% de ocupação** (limite 40%) → cabem mais 34 cabos.
- Eletroduto de 25 mm: máximo de 6 cabos; nenhuma derivação passa de 4.
- Afastamento de projeto de 200 mm da energia e cruzamentos a 90° (NBR 16415, 6.1).

---

## SLIDE 7: Salas Técnicas e Prumada
- **ER e TR: 3,50 × 4,50 m (15,75 m²)** — acima do mínimo recomendado de 3,0 × 3,0 m.
- **Porta de 1,00 × 2,10 m** (mínimo da NBR 16415, 5.1.3), altura livre de 3,35 m, 500/200 lx, piso antiestático, climatização dedicada (18–27 °C).
- Áreas livres de 1,8 a 2,0 m na frente e atrás dos racks (mínimo de 0,90 m).
- Nobreaks senoidais de 3,0 kVA (ER) e 1,5 kVA (TR), circuitos dedicados.
- **2 shafts de 200 × 600 mm** (Tabela C.1, até 600 m²) dentro das salas: SH-A com o backbone e SH-B de reserva; selagem corta-fogo em todas as passagens (Anexo D).

---

## SLIDE 8: Projeto BIM
- Modelo **IFC4 (ISO 16739-1)** em `bim/clinica_cabeamento.ifc`, **validado sem erros** (IfcOpenShell).
- Contém paredes, lajes, portas, escadas, 26 espaços, 57 `IfcOutlet`, 8 câmeras, 4 APs, eletrocalhas, cabos de backbone, racks, nobreaks, shafts e selagens.
- Cada ponto carrega ID e comprimento calculado do enlace.
- Plantas, vistas 3D e tabela de enlaces (Apêndice A) são geradas do mesmo modelo — mostrar plantas e vista 3D.
- **Maior enlace: 26,2 m** (limite de 90 m); média de 19,9 m.

---

## SLIDE 9: Orçamento de Materiais e Equipamentos
- 1. Cabos: **R$ 13.446,83** (5 caixas Cat6 **LSZH** GigaLan Green — 1.373,1 m + 10%; OM3; Cat6A)
- 2. Conectividade passiva e cordões: **R$ 12.815,90**
- 3. Caminhos, racks e selagem: **R$ 12.924,84**
- 4. Energia ininterrupta: **R$ 8.387,63** (nobreak on-line 3 kVA SNMP + 1,5 kVA)
- 5. **Equipamentos ativos: R$ 31.055,62** — 2 switches 48 PoE+ / 4 SFP+ 10G, 4 transceptores 10GBASE-SR, firewall FortiGate 40F, 4 APs Wi-Fi 6, 8 câmeras IP PoE, NVR 16 canais
- **Subtotal de materiais: R$ 78.630,82 (82,8%)**
- ~71% do valor com fonte identificada (lojas nacionais e SINAPI 97238); restante estimado.

---

## SLIDE 10: Mão de Obra, Configuração e Certificação
- Montagem de caminhos, lançamento, conectorização, terminação (69 Cat6 + 8 Cat6A) e fusões.
- Configuração dos ativos: VLANs, PoE, Wi-Fi clínico/visitantes, CFTV e firewall.
- **Certificação de 73 enlaces metálicos** (Seção 7 e Anexo A da NBR 14565) + ensaio de atenuação das 6 fibras.
- Identificação, documentação *as-built* e ART.
- **Subtotal de mão de obra: R$ 16.340,00 (17,2%)**
- Fora do escopo: computadores, telefones, servidores, licenças e obras civis.

---

## SLIDE 11: Consolidação
- Materiais e equipamentos: R$ 78.630,82 (82,8%) — dos quais ativos R$ 31.055,62 (32,7%)
- Mão de obra e serviços: R$ 16.340,00 (17,2%)
- **Total: R$ 94.970,82 — cerca de R$ 1.376,39 por ponto com a rede funcionando**
- Só infraestrutura passiva + serviços de cabeamento: cerca de R$ 890 por ponto certificado.

---

## SLIDE 12: Considerações Finais
- Projeto aderente à NBR 14565:2025 e à NBR 16415:2021, com cada requisito verificado (tabela no Capítulo 4 do relatório).
- Expansão sem obra: 27 portas livres (28,1%), espaço para mais 34 cabos na eletrocalha, shaft SH-B livre.
- Limitação: leiaute hipotético; em obra real, compatibilizar com arquitetura, elétrica, climatização e gases medicinais usando o modelo IFC.

---

## SLIDE 13: Referências (ABNT NBR 6023)
- ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. **NBR 5410**: instalações elétricas de baixa tensão. Rio de Janeiro: ABNT, 2004.
- ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. **NBR 16415**: caminhos e espaços para cabeamento estruturado. Rio de Janeiro: ABNT, 2021.
- ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. **NBR 17040**: equipotencialização da infraestrutura de cabeamento para telecomunicações e cabeamento estruturado em edifícios e outras estruturas. Rio de Janeiro: ABNT, 2022.
- ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. **NBR 14565**: cabeamento estruturado para edifícios comerciais. Rio de Janeiro: ABNT, 2025a.
- ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. **NBR 14705**: cabos internos para telecomunicações – classificação quanto ao comportamento frente à chama. Rio de Janeiro: ABNT, 2025b.
- INTERNATIONAL ORGANIZATION FOR STANDARDIZATION. **ISO 16739-1**: industry foundation classes (IFC) for data sharing in the construction and facility management industries – part 1: data schema. Genebra: ISO, 2018.
- KUROSE, J. F.; ROSS, K. W. **Redes de computadores e a Internet**: uma abordagem top-down. 8. ed. São Paulo: Pearson, 2021.
- SOARES, L. F. G.; LEMOS, G.; COLCHER, S. **Redes de computadores**: das LANs, MANs e WANs às redes ATM. 2. ed. Rio de Janeiro: Campus, 1995.
- TANENBAUM, A. S.; FEAMSTER, N.; WETHERALL, D. J. **Redes de computadores**. 6. ed. São Paulo: Pearson, 2021.
- TELECOMMUNICATIONS INDUSTRY ASSOCIATION. **ANSI/TIA-568.0-E**: generic telecommunications cabling for customer premises. Arlington: TIA, 2020.
