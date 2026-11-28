# Especificação de Projeto: Cabeamento Estruturado para Clínica Médica de Médio Porte (CliniRede)

**Disciplina:** Redes de Computadores e Comunicação de Dados — UFMA (Engenharia da Computação)  
**Professor:** Msc. Cláudio Aroucha  
**Equipe 10:** Ronaldy Lima, Luã, Felipe Almada  
**Data:** 28 de Novembro de 2026  

---

## 1. Intent e o "Porquê" (Objetivo do Projeto)
Desenvolver um projeto completo de cabeamento estruturado e caminhos de infraestrutura para uma edificação comercial de médio porte, garantindo conformidade estrita com as normas brasileiras:
- **ABNT NBR 14565:2025** (Cabeamento estruturado para edifícios comerciais);
- **ABNT NBR 16415:2021** (Caminhos e espaços para cabeamento estruturado).

O projeto atende a um estudo de caso realístico: a **Clínica Médica "CliniRede"**, especializada em consultas eletivas e exames diagnósticos ambulatoriais simples (eletrocardiograma, ultrassonografia, análises clínicas laboratoriais rápidas).

O objetivo é fornecer toda a documentação de engenharia necessária: dimensionamento de pontos, topologia hierárquica, salas técnicas, rotas físicas, modelo/representação BIM, lista quantitativa de materiais com orçamento (BOM) e roteiro de apresentação em 15 minutos.

---

## 2. Metas (Goals), Não-Metas (Non-Goals) e Anti-Metas (Anti-Goals)

### Metas (Goals):
- **G1:** Atender 100% dos 7 tópicos da ementa do trabalho definida pelo professor Cláudio Aroucha.
- **G2:** Dimensionar áreas de trabalho (WA), tomadas de telecomunicações (TO), cabeamento horizontal, armários de telecomunicação (TR), cabeamento de backbone, sala de equipamentos (ER) e entrada de facilidades (EF).
- **G3:** Garantir que todos os canais de cabeamento horizontal respeitem o limite de 90 m de lance rígido (+ 10 m de patch cords = 100 m máx).
- **G4:** Apresentar a modelagem BIM e plantas baixas com a rota de eletrocalhas, shafts, racks e pontos de rede, resolvendo a limitação da equipe através de geração paramétrica/IFC e pranchas gráficas prontas para inserção no relatório e apresentação.
- **G5:** Elaborar a planilha orçamentária (BOM) com preços reais e marcas consolidadas (ex: Furukawa, Legrand, APC/Schneider).
- **G6:** Gerar o documento final completo em PDF no padrão ABNT com referências bibliográficas antes do prazo de entrega (06/12/2026) e slides para a defesa de 15 min (07/12/2026).

### Não-Metas (Non-Goals):
- Configuração aprofundada de switches/roteadores (VLANs específicas, protocolos de roteamento OSPF/BGP, etc.) — o foco estrito é a infraestrutura passiva (camada física L1/L2 passivo) de acordo com a NBR 14565 e NBR 16415.
- Modelagem predial hipercomplexa de alvenaria/estrutural civil além do estritamente necessário para demonstrar os espaços e caminhos de telecomunicações.

### Anti-Metas (Anti-Goals):
- Não produzir modelos BIM inalcançáveis para a equipe ou incompatíveis com visualizadores gratuitos (evitar que o aluno fique travado sem conseguir abrir ou exportar imagens).
- Não violar normas ABNT (ex: taxa de ocupação de eletrocalhas acima de 40% inicial, cabos horizontais acima de 90m, ou ausência de separação física entre cabos de dados e rede elétrica).

---

## 3. Restrições e Prazos

- **Entrega do Relatório (PDF via SIGAA):** 06/12/2026.
- **Apresentação em Sala:** 07/12/2026 (tempo fixo de 15 minutos).
- **Composição da Equipe:** Ronaldy Lima, Luã e Felipe Almada (Equipe 10).
- **Nível de conhecimento prévio da equipe em BIM:** Nulo/Iniciante — a solução técnica deve fornecer modelos prontos, visualizáveis em navegadores web ou visualizadores livres (IFC/Autodesk Viewer online/BIMvision/imagens isométricas 3D de alta qualidade).

---

## 4. Abordagens Analisadas e Decisão

### Abordagem 1: Edificação Comercial de 2 Pavimentos (Térreo + 1º Andar) — **SELECIONADA**
- **Área total:** ~480 m² (240 m² por pavimento).
- **Prós:**
  - Evidencia com extrema clareza a hierarquia de subsistemas: Sala de Equipamentos (ER) no térreo e Sala de Telecomunicações (TR) no 1º pavimento.
  - Justifica formalmente a existência de um **Backbone de Edifício** e de um **Shaft vertical de telecomunicações**, requisitos chave das NBR 14565 e 16415.
  - Distâncias de cabeamento horizontal ficam perfeitamente confortáveis dentro de 35 a 45 metros (muito abaixo do teto de 90m).
- **Contras:** Requer modelar dois pavimentos interligados por prumada vertical.

### Abordagem 2: Edificação Térrea Única (~480 m² em único piso) — *DESCARTADA*
- **Prós:** Modelagem plana de um único pavimento.
- **Contras:** Dificulta a justificativa de ter mais de um armário de telecomunicações (TR) e enfraquece a defesa de subsistema de backbone e shaft vertical de telecomunicações na apresentação de engenharia.

---

## 5. Arquitetura da Solução Técnica

### 5.1 Estudo de Caso: Clínica Médica CliniRede
- **Térreo (240 m²):**
  - Recepção e Espera Principal (4 pontos de rede para recepcionistas + 1 ponto para impressora de etiquetas/recibos).
  - Triagem e Enfermagem (2 pontos).
  - Consultórios 1 a 4 (2 pontos por consultório = 8 pontos).
  - Sala de Ultrassonografia e Sala de ECG (2 pontos cada = 4 pontos, com suporte a tráfego DICOM/imagens).
  - Laboratório de Coleta Rápida (2 pontos).
  - Copa/Descanso e Sanitários.
  - **Sala de Equipamentos (ER / MDF):** 6 m² com controle de acesso e ar-condicionado 24/7. Abriga Rack 19" 42U fechado, Entrada de Facilidades (EF) da operadora, switch core, servidores locais de prontuário eletrônico e no-break senoidal.
  - Pontos complementares: 2 Pontos de Acesso Wi-Fi no teto (PoE) + 4 Câmeras CFTV IP internas/externas.

- **1º Andar (240 m²):**
  - Recepção secundária (2 pontos).
  - Consultórios 5 a 8 (2 pontos por consultório = 8 pontos).
  - Setor Financeiro / Faturamento (4 estações = 8 pontos).
  - Diretoria / Coordenação Clínica (2 pontos).
  - Sala de Reuniões / Telemedicina (4 pontos: mesa + display videoconferência).
  - Suporte de TI (2 pontos).
  - **Sala de Telecomunicações do Andar (TR / IDF):** 4 m², abrigando Rack 19" 24U ou 42U com patch panels, switch de distribuição/acesso PoE e no-break.
  - Pontos complementares: 2 APs Wi-Fi + 4 Câmeras CFTV IP.

### 5.2 Subsistemas Funcionais (NBR 14565)
1. **Área de Trabalho (WA):** Cada posto de trabalho conta com no mínimo 2 tomadas RJ-45 (1 para dados/computador + 1 para voz sobre IP / uso geral) conectorizadas em padrão T568A.
2. **Cabeamento Horizontal (HC):** Cabos U/UTP Categoria 6 (250 MHz) 100% cobre homologados Anatel, capas LSZH (baixa emissão de fumaça e zero halogênios) para ambientes fechados.
3. **Backbone Vertical:** Link redundante entre ER (Térreo) e TR (1º Andar):
   - Link Principal: Cabo óptico tight buffer multimodo 6 fibras OM3 (suporta 10G a 300m) terminado em DIOs (Distribuidores Internos Ópticos).
   - Link de Contingência: Lance de 4 cabos U/UTP Cat6A.
4. **Caminhos e Espaços (NBR 16415):**
   - Eletrocalhas perfuradas galvanizadas (100x50 mm e 150x50 mm) correndo pelo entreforro nos corredores principais.
   - Taxa de ocupação máxima inicial de 40%, garantindo 60% de folga para expansão futura.
   - Shaft vertical fechado com selagem corta-fogo (*firestop*) na passagem de laje entre térreo e 1º andar.
   - Separação mínima de 20 cm em relação à fiação de energia elétrica não blindada.

### 5.3 Estratégia do Projeto BIM e Renderização Gráfica
- Desenvolveremos uma especificação dimensional exata das plantas do Térreo e 1º Andar.
- **Geração Direta de Imagens:** Geraremos via scripts dedicados as imagens de planta baixa em alta definição (formato PNG/PDF) contendo os ambientes, cotas, localização das tomadas (TO), rotas de eletrocalhas e posicionamento das salas técnicas (ER e TR). Essas imagens serão salvas na pasta `figuras/` e incorporadas diretamente no documento LaTeX com legendas, fontes e rótulos (`\caption{...}`, `\label{...}`).
- **Modelo BIM Paramétrico Aberto (.ifc):** Geraremos o arquivo BIM padronizado ISO 16739 (`clinica_cabeamento.ifc`) contendo a geometria dos dois pavimentos, salas técnicas, eletrocalhas e racks.
- **Visualização Web Gratuita (Autodesk Viewer):** O usuário poderá abrir o arquivo `.ifc` diretamente no navegador (sem instalar nada) no Autodesk Viewer gratuito para passear em 3D, rotacionar e tirar capturas de tela adicionais caso queira enriquecer a apresentação ou o relatório.

### 5.4 Cálculo Monetário / Orçamento Completo (Materiais + Mão de Obra Especializada)
O cálculo atenderá integralmente à exigência do professor de computar materiais e serviços de instalação:
1. **Materiais Passivos e Infraestrutura:**
   - Cabos UTP Cat6 LSZH (caixas de 305m) e cabo óptico tight buffer OM3.
   - Conectividade passiva (keystones RJ-45 Cat6, patch panels 24 portas, DIO 19", pig-tails, acopladores LC duplex, patch cords e cordões ópticos).
   - Caminhos metálicos (eletrocalhas perfuradas galvanizadas 100x50 mm, curvas, tês, emendas, suspensões roscadas, shaft e selagem corta-fogo *firestop* NBR 16415 Anexo D).
   - Gabinetes (Rack 19" 42U para ER e Rack 19" 24U para TR, organizadores de cabos 1U, bandejas e PDUs com proteção contra surtos).
   - Alimentação ininterrupta (Nobreaks senoidais bivolt 3kVA para ER e 1.5kVA para TR).
2. **Mão de Obra e Serviços de Engenharia (Labor Costs):**
   - Instalação e fixação de infraestrutura aérea (suportes, eletrocalhas e shafts) [R$/metro].
   - Lançamento de cabos de dados UTP Cat6 e cabo óptico [R$/metro ou R$/ponto].
   - Conectorização e montagem de tomadas RJ-45 e patch panels [R$/ponto conectorizado].
   - Fusão óptica de precisão por núcleo e montagem de DIO [R$/fusão].
   - Montagem física, conectorização e acomodação de racks e organizadores de cabos [R$/rack].
   - **Certificação de Enlaces Permanentes:** Teste de certificação conforme NBR 14565 Seção 7 com certificador de cabos homologado (ex: Fluke Networks DSX-5000/8000), incluindo emissão de relatórios gráficos de conformidade (NEXT, Perda de Retorno, Atenuação, etc.) [R$/ponto certificado].
   - Mão de obra de coordenação técnica e emissão de ART/laudo de engenharia.

### 5.5 Estrutura Modular em LaTeX
- O relatório será escrito em **LaTeX** estruturado em múltiplos arquivos na pasta `relatorio_latex/`:
  - `main.tex`: documento principal, configuração de pacotes (abnTeX2 / geometry / graphicx / booktabs / hyperref), capa institucional UFMA, folha de rosto, listas automáticas e inclusão dos capítulos.
  - `capitulos/`: arquivos `.tex` separados para cada uma das 7 seções obrigatórias.
  - `figuras/`: repositório das imagens vetoriais e capturas 3D/BIM.
  - `referencias.bib`: base de dados bibliográfica no padrão ABNT contendo as normas NBR 14565:2025, NBR 16415:2021 e literaturas de redes de computadores.
- Compatibilidade total com a extensão **LaTeX Workshop** no VS Code e plataformas web como Overleaf.

---

## 6. O que fica a cargo do construtor/implementador
- Elaboração dos roteiros textuais das seções 1 a 7 do relatório em PDF.
- Criação dos scripts/arquivos para visualização BIM e esquemáticos das plantas.
- Montagem da tabela detalhada de custos e fornecedores de referência.
- Elaboração do roteiro e dos slides de apresentação cronometrados para 15 minutos.
