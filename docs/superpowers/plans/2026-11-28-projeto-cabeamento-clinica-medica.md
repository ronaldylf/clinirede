# Implementação do Projeto de Cabeamento Estruturado - Clínica Médica CliniRede

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) ou superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Desenvolver o projeto completo de cabeamento estruturado e caminhos de infraestrutura da Clínica Médica CliniRede (2 pavimentos, ~480 m²) em conformidade estrita com as normas ABNT NBR 14565:2025 e ABNT NBR 16415:2021, gerando o relatório técnico em LaTeX pronto para compilação/visualização no VS Code, as plantas baixas e modelo BIM (.ifc), a planilha orçamentária detalhada com materiais e mão de obra, e os slides da apresentação de 15 minutos.

**Architecture:** O projeto adota uma estrutura modular em LaTeX (`relatorio_latex/`) com capítulos independentes para cada uma das 7 seções normativas da ementa acadêmica, acoplado a scripts de geração automatizada de diagramas/plantas e modelo paramétrico BIM (.ifc), garantindo rastreabilidade com as normas ABNT e visualização imediata no VS Code via LaTeX Workshop ou Overleaf.

**Tech Stack:** LaTeX (abnTeX2 / artigo técnico de engenharia), BibTeX (`referencias.bib`), Python 3.14 (geração de plantas baixas vetoriais em alta resolução e modelagem IFC/BIM), Markdown.

**Spec:** `docs/superpowers/specs/2026-11-28-projeto-cabeamento-clinica-medica-design.md`

## Global Constraints

- **Normas Mandatórias:** ABNT NBR 14565:2025 e ABNT NBR 16415:2021.
- **Topologia:** Estrela hierárquica (ER com BD/MC no térreo + TR com FD no 1º andar).
- **Distância Máxima de Cabeamento Horizontal:** 90 m de enlace permanente + 10 m de cordões (máximo 100 m no canal).
- **Taxa de Ocupação de Caminhos:** Máximo 40% inicial de ocupação em eletrocalhas e eletrodutos (NBR 16415 Anexo B).
- **Orçamento (BOM):** Deve conter materiais passivos, infraestrutura de sustentação e **mão de obra especializada** (lançamento, conectorização, fusão óptica e certificação com Fluke).
- **Apresentação:** Roteiro e slides cronometrados estritamente para 15 minutos.

## Review Focus

1. **Conformidade de Distâncias:** Nenhum ponto de rede horizontal pode ultrapassar 90 m (verificar comprimento máximo nos dois pavimentos).
2. **Cálculo de Ocupação das Eletrocalhas:** Aplicação estrita da fórmula do Anexo B da NBR 16415 para garantir ocupação < 40%.
3. **Composição da Mão de Obra:** Inclusão de testes de certificação de rede (NEXT, Atenuação, Return Loss) e fusões ópticas, além do lançamento físico.
4. **Interferência Eletromagnética (EMI):** Separação mínima de 20 cm em relação aos condutores de energia elétrica não blindados.
5. **Autonomia e Facilidade BIM:** Garantir que as imagens geradas estejam salvas em `figuras/` prontas para compilação e que o `.ifc` abra perfeitamente no Autodesk Viewer gratuito.

---

### Task 1: Estrutura Modular do Projeto em LaTeX e Bibliografia ABNT

**Files:**
- Create: `relatorio_latex/main.tex`
- Create: `relatorio_latex/referencias.bib`
- Create: `relatorio_latex/figuras/.gitkeep`

**Interfaces:**
- Consumes: Especificação do projeto e referências oficiais da UFMA / ABNT.
- Produces: Esqueleto compilável do documento acadêmico com suporte a `\input{capitulos/...}` e citações BibTeX.

- [ ] **Passo 1: Criar o arquivo de referências bibliográficas `relatorio_latex/referencias.bib`**
  Incluir as entradas formais no padrão BibTeX/ABNT para:
  - `ABNT:NBR14565:2025`
  - `ABNT:NBR16415:2021`
  - Livros de referência (Tanenbaum & Wetherall, Kurose & Ross, Soares).
- [ ] **Passo 2: Criar o documento principal `relatorio_latex/main.tex`**
  Configurar preâmbulo com pacotes `geometry`, `inputenc`, `babel` (brazil), `graphicx`, `booktabs`, `amsmath`, `hyperref`, dados da UFMA, Engenharia da Computação, Prof. Cláudio Aroucha, Equipe 10 (Ronaldy Lima, Luã, Felipe Almada), sumário automático e estrutura dos 7 capítulos.
- [ ] **Passo 3: Validar a sintaxe do arquivo LaTeX gerado**
  Verificar se todas as tags de abertura e fechamento coincidem e se os caminhos de arquivos relativos estão corretos.

---

### Task 2: Capítulos 1, 2, 3 e 4 do Relatório (Fundamentação Técnica e Normativa)

**Files:**
- Create: `relatorio_latex/capitulos/01_contextualizacao.tex`
- Create: `relatorio_latex/capitulos/02_elementos_funcionais.tex`
- Create: `relatorio_latex/capitulos/03_interconexao_hierarquia.tex`
- Create: `relatorio_latex/capitulos/04_localizacao_caminhos.tex`

**Interfaces:**
- Consumes: `docs/superpowers/specs/2026-11-28-projeto-cabeamento-clinica-medica-design.md`, `NBR14565-2025.md` e `NBR16415-2021.md`.
- Produces: Texto acadêmico formal e tabelas de dimensionamento dos subsistemas.

- [ ] **Passo 1: Escrever `01_contextualizacao.tex`**
  Apresentar a Clínica Médica CliniRede, estrutura predial de 2 pavimentos (240 m² cada, total 480 m²), perfil de usuários, fluxo de atendimento, serviços médicos e requisitos de tráfego de dados (prontuários eletrônicos, imagens de exames DICOM, VoIP, CFTV IP e Wi-Fi).
- [ ] **Passo 2: Escrever `02_elementos_funcionais.tex`**
  Mapeamento de acordo com a NBR 14565: Áreas de Trabalho (WA), Cabeamento Horizontal (Cat6 LSZH), Armários de Telecomunicações (TR no 1º piso), Cabeamento de Backbone (OM3 6 fibras + Cat6A redundante), Sala de Equipamentos (ER no térreo) e Entrada de Facilidades (EF).
- [ ] **Passo 3: Escrever `03_interconexao_hierarquia.tex`**
  Topologia estrela hierárquica, distribuição geral (BD/MC na ER) interligando ao distribuidor de piso (FD no TR), método de conexão cruzada (*cross-connect*), padrão de terminação T568A e diagrama de blocos lógicos.
- [ ] **Passo 4: Escrever `04_localizacao_caminhos.tex`**
  Aplicação da NBR 16415: Dimensionamento de salas técnicas (ER de 6 m² com controle de temperatura e acesso; TR de 4 m²), eletrocalhas perfuradas galvanizadas no entreforro, taxa de ocupação < 40% (Anexo B), regras de curvatura, shafts verticais (Anexo C) e selagem corta-fogo *firestop* (Anexo D).
- [ ] **Passo 5: Verificar consistência cruzada entre os capítulos**
  Conferir se os números de pontos e salas batem exatamente entre os capítulos 1, 2, 3 e 4.

---

### Task 3: Geração Automatizada das Plantas Baixas e Modelo BIM (.ifc)

**Files:**
- Create: `scripts/gerar_plantas_e_bim.py`
- Create: `relatorio_latex/figuras/planta_baixa_terreo.png`
- Create: `relatorio_latex/figuras/planta_baixa_primeiro_andar.png`
- Create: `relatorio_latex/figuras/diagrama_hierarquia.png`
- Create: `bim/clinica_cabeamento.ifc`
- Create: `bim/README_VISUALIZACAO_BIM.md`

**Interfaces:**
- Consumes: Layout dimensional da clínica (20m x 12m por piso).
- Produces: Imagens de engenharia em alta definição inseridas no relatório e modelo BIM aberto visualizável no navegador.

- [ ] **Passo 1: Escrever o script Python `scripts/gerar_plantas_e_bim.py`**
  - Desenhar as plantas baixas arquitetônicas do Térreo e do 1º Andar com salas, portas, rotas das eletrocalhas principais, shafts, racks e tomadas RJ-45 de telecomunicações.
  - Exportar as imagens em formato PNG de alta resolução para `relatorio_latex/figuras/`.
  - Gerar o diagrama de hierarquia de subsistemas (ER, TR, Backbone, WA).
  - Gerar o arquivo BIM `.ifc` padronizado ou modelo 3D contendo as paredes, racks e eletrocalhas.
- [ ] **Passo 2: Executar o script e validar a geração de todos os artefatos gráficos**
  Confirmar que as imagens foram salvas e possuem legibilidade para o leitor.
- [ ] **Passo 3: Criar o guia prático `bim/README_VISUALIZACAO_BIM.md`**
  Instruções passo a passo de como a equipe pode arrastar o arquivo `.ifc` no Autodesk Viewer gratuito para girar em 3D e tirar capturas de tela adicionais.

---

### Task 4: Planilha Orçamentária Completa (BOM) com Materiais e Mão de Obra

**Files:**
- Create: `relatorio_latex/capitulos/06_calculo_monetario.tex`
- Create: `orcamento/planilha_materiais_e_mao_de_obra.md`

**Interfaces:**
- Consumes: Levantamento de quantitativos (pontos, cabos, racks, eletrocalhas) e cotações de mercado.
- Produces: Tabela detalhada de custos de materiais + tabela detalhada de custos de serviços de engenharia/mão de obra.

- [ ] **Passo 1: Dimensionar os quantitativos exatos**
  - Cabo Cat6 LSZH: cálculo de distância média por ponto + sobras técnicas de 20% (caixas de 305m).
  - Conectores RJ-45 Cat6, patch panels 24 portas, patch cords, DIO, conectores ópticos LC, cordões.
  - Eletrocalhas 100x50mm, emendas, suportes de teto, curvas, racks 19" 42U e 24U, PDUs e No-breaks.
- [ ] **Passo 2: Mapear os custos unitários de mão de obra especializada**
  - Lançamento de cabos UTP e fibra por metro.
  - Conectorização de tomadas e patch panels por ponto.
  - Fusão óptica em DIO por terminação.
  - Montagem de racks e organização por unidade.
  - **Certificação de Enlaces Permanentes com equipamento Fluke DSX por ponto** com laudo técnico.
- [ ] **Passo 3: Escrever `06_calculo_monetario.tex`**
  Inserir as tabelas formatadas em LaTeX com subtotais de Materiais, subtotais de Mão de Obra, BDI/Impostos e Custo Total do Projeto.

---

### Task 5: Capítulos 5 e 7 (Projeto BIM no Relatório e Considerações Finais)

**Files:**
- Create: `relatorio_latex/capitulos/05_projeto_bim.tex`
- Create: `relatorio_latex/capitulos/07_consideracoes_finais.tex`

**Interfaces:**
- Consumes: Imagens geradas na Task 3 e conclusões normativas das NBRs.
- Produces: Seções 5 e 7 prontas para compilação.

- [ ] **Passo 1: Escrever `05_projeto_bim.tex`**
  Apresentar a metodologia BIM adotada (Modelagem da Informação da Construção), inclusão das pranchas das plantas baixas com figuras referenciadas no texto, vistas tridimensionais, traçado dos caminhos de cabos e integração das disciplinas de telecomunicações e arquitetura.
- [ ] **Passo 2: Escrever `07_consideracoes_finais.tex`**
  Destacar a conformidade com as normas ABNT NBR 14565:2025 e NBR 16415:2021, análise da vida útil da infraestrutura (mínimo de 10 a 15 anos), escalabilidade da rede (capacidade de expansão de 60% nos caminhos e reserva de portas nos racks) e considerações da equipe.

---

### Task 6: Estruturação dos Slides de Apresentação (15 Minutos)

**Files:**
- Create: `apresentacao/slides_apresentacao_15min.md`
- Create: `apresentacao/roteiro_de_fala_equipe10.md`

**Interfaces:**
- Consumes: Todo o conteúdo do relatório final.
- Produces: Roteiro slide a slide para a apresentação do dia 07/12 com divisão clara de falas para Ronaldy, Luã e Felipe Almada e controle de cronômetro (15 minutos).

- [ ] **Passo 1: Elaborar a estrutura dos 12 a 14 slides em `slides_apresentacao_15min.md`**
  Slide 1: Capa (Equipe 10, Prof. Cláudio Aroucha, UFMA);
  Slide 2: Contextualização e Estudo de Caso (Clínica CliniRede);
  Slide 3: Requisitos Normativos (NBR 14565:2025 e NBR 16415:2021);
  Slide 4: Elementos Funcionais e Quantitativo de Pontos;
  Slide 5: Topologia e Hierarquia dos Subsistemas (Backbone OM3 + Horizontal Cat6);
  Slide 6: Salas Técnicas (ER e TR) e Caminhos de Infraestrutura;
  Slide 7: Projeto BIM e Plantas Baixas (Térreo e 1º Andar);
  Slide 8: Ocupação de Eletrocalhas e Selagem Corta-Fogo;
  Slide 9: Orçamento de Materiais e Equipamentos;
  Slide 10: Orçamento de Mão de Obra e Certificação Fluke;
  Slide 11: Investimento Total e Viabilidade Técnica;
  Slide 12: Considerações Finais e Escalabilidade;
  Slide 13: Referências Bibliográficas (Formato ABNT).
- [ ] **Passo 2: Escrever o `roteiro_de_fala_equipe10.md`**
  Distribuição dos minutos e conteúdos entre Ronaldy, Luã e Felipe para garantir que a equipe não ultrapasse os 15 minutos em sala.

---

### Task 7: Compilação, Validação e Guia de Visualização no VS Code

**Files:**
- Create: `GUIA_VISUALIZACAO_VSCODE.md`
- Modify: `relatorio_latex/main.tex` (ajustes finos se necessário)

**Interfaces:**
- Consumes: Todo o projeto LaTeX finalizado.
- Produces: PDF compilado ou instruções diretas de 1 clique para compilação local (LaTeX Workshop / MiKTeX) e Overleaf.

- [ ] **Passo 1: Criar o `GUIA_VISUALIZACAO_VSCODE.md`**
  Explicar como ativar o LaTeX Workshop no VS Code com live reload ao salvar, como instalar o MiKTeX via winget se desejar compilar offline na máquina, e como subir no Overleaf em caso de preferência por nuvem.
- [ ] **Passo 2: Realizar verificação completa de todos os 7 itens exigidos pelo professor Cláudio Aroucha**
  Checklist final de validação item por item.
