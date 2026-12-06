# AGENTS.md — Diretrizes e Contexto do Projeto CliniRede

Este documento serve como guia de contexto, normas e instruções operacionais para agentes e desenvolvedores que atuam neste repositório.

---

## 1. Contexto Acadêmico e Institucional

- **Instituição:** Universidade Federal do Maranhão (UFMA)
- **Curso:** Engenharia da Computação
- **Disciplina:** Redes de Computadores e Comunicação de Dados
- **Professor:** Msc. Cláudio Aroucha
- **Equipe 10:** Ronaldy Lima França, Luã Coimbra Santiago Saunders e Felipe Augusto Sousa de Almada
- **Prazos:**
  - **06/12/2026:** Entrega do relatório técnico em PDF via SIGAA.
  - **07/12/2026:** Apresentação oral e defesa do projeto em sala de aula (duração estrita de 15 minutos).

---

## 2. O que é o Projeto

O **CliniRede** é um projeto de engenharia de infraestrutura de telecomunicações e cabeamento estruturado para uma edificação comercial de médio porte: uma **clínica médica de consultas e exames diagnósticos ambulatoriais simples** (ECG, Ultrassonografia, análises clínicas laboratoriais rápidas).

### Características da Edificação:
- **Área Total:** ~480 m² dividida em 2 pavimentos (240 m² no Térreo + 240 m² no 1º Andar).
- **Térreo:** Recepção geral, triagem, 4 consultórios médicos, 2 salas de exames, laboratório de coleta e a **Sala de Equipamentos (ER, 3,50 × 4,50 m, BD + FD do térreo)** com Rack 42U, servidores de prontuário eletrônico e entrada de facilidades (EF) da operadora.
- **1º Andar:** Consultórios 5 a 8, faturamento/financeiro, diretoria, suporte de TI, sala de reuniões/telemedicina e a **Sala de Telecomunicações de Andar (TR, 3,50 × 4,50 m, FD)** com Rack 24U.

---

## 3. Normas Técnicas Mandatórias

Todo o dimensionamento, topologia e caminhos físicos baseiam-se estritamente nas normas brasileiras vigentes disponibilizadas no repositório:
1. **ABNT NBR 14565:2025** (*Cabeamento estruturado para edifícios comerciais*):
   - Topologia estrela hierárquica (Distribuidor de Edifício BD (combinado ao FD do térreo) na ER $\leftrightarrow$ Distribuidor de Piso FD no TR $\leftrightarrow$ Tomadas TO nas Áreas de Trabalho WA).
   - Cabeamento horizontal em par trançado balanceado Categoria 6 U/UTP (LSZH, 100% cobre).
   - Limite físico: máximo de 90 m para enlace permanente + 10 m de cordões (total máximo de 100 m de canal).
   - Backbone vertical redundante: enlace óptico multimodo OM3 (6 fibras) + contingência em cobre Cat6A interligando ER e TR.
   - Padrão de pinagem: T568A.
2. **ABNT NBR 16415:2021** (*Caminhos e espaços para cabeamento estruturado*):
   - Salas técnicas com controle ambiental, porta corta-fogo (mínimo 0,90 x 2,00 m abrindo para fora) e iluminação adequada.
   - Eletrocalhas perfuradas galvanizadas no entreforro com taxa de ocupação máxima inicial limitada a **40%** (Anexo B).
   - Shaft vertical exclusivo para telecomunicações com selagem corta-fogo (*firestop*) na passagem entre lajes (Anexo C e Anexo D).
   - Afastamento mínimo de 20 cm em relação à rede elétrica de potência não blindada.

---

## 4. Estrutura Obrigatória dos 7 Tópicos de Entrega

1. **Contextualização do estudo de caso**
2. **Elementos funcionais**
3. **Interconexão e hierarquia dos subsistemas**
4. **Localização dos elementos funcionais e caminhos de infraestrutura**
5. **Projeto BIM do estudo de caso**
6. **Cálculo monetário dos materiais e mão de obra especializada (BOM)**
7. **Considerações finais**
* **Referências Bibliográficas:** Obrigatórias no formato ABNT (NBR 6023).

---

## 5. Arquitetura Técnica dos Entregáveis

- **Relatório em LaTeX (`relatorio_latex/`):**
  - Documento modular com arquivo principal `main.tex`, capítulos em `capitulos/` e bibliografia em `referencias.bib`.
  - Configurado para compilação local (com visualização em tempo real no VS Code via extensão **LaTeX Workshop**) ou em nuvem no Overleaf.
- **Modelagem BIM e Representação Gráfica:**
  - Script Python (`scripts/gerar_plantas_e_bim.py`) que gera automaticamente as plantas baixas em alta resolução 2D (`relatorio_latex/figuras/`) com legendas e símbolos de tomadas, racks e eletrocalhas.
  - Arquivo padronizado aberto ISO 16739 **`bim/clinica_cabeamento.ifc`**, visualizável gratuitamente no navegador através do **Autodesk Viewer**.
- **Orçamento (BOM):**
  - Deve conter tanto insumos passivos/equipamentos quanto a **mão de obra especializada** (lançamento, conectorização, fusão óptica, montagem de racks e certificação com scanner de precisão Fluke DSX conforme NBR 14565 Seção 7).
- **Apresentação de 15 Minutos:**
  - Slides e roteiro cronometrado para divisão equilibrada entre os integrantes da Equipe 10 (Ronaldy Lima, Luã e Felipe Almada).

---

## 6. Skills e Metodologias Utilizadas

O desenvolvimento deste projeto foi estruturado seguindo as seguintes skills do framework agentic:

- **`superpowers:brainstorming`:** Definição do escopo, exploração do estudo de caso (clínica médica em 2 pavimentos), alinhamento de requisitos e criação da especificação inicial.
- **`superpowers:writing-plans`:** Quebra sistemática dos objetivos em tarefas executáveis com critérios claros de sucesso, constraints globais e review focus.
- **`superpowers:executing-plans`:** Execução nativa contínua tarefa por tarefa sem interrupções desnecessárias, mantendo a rastreabilidade das decisões de engenharia.
- **`superpowers:test-driven-development`:** Validação contínua da sintaxe do LaTeX, testes dos scripts geradores de imagem/IFC e verificação cruzada dos cálculos quantitativos e orçamentários.
- **`superpowers:verification-before-completion`:** Conferência rigorosa contra cada um dos 7 tópicos da ementa antes da entrega final.

---

## 7. Instruções para Agentes

1. **Rastreabilidade Normativa:** Qualquer parâmetro de projeto (raio de curvatura, ocupação de eletrocalha, dimensões de sala, distâncias de cabo) deve citar a respectiva seção da NBR 14565:2025 ou NBR 16415:2021.
2. **Modularidade:** Manter o texto do relatório fatiado por capítulos em `relatorio_latex/capitulos/` para facilitar edições e revisões pontuais.
3. **Consistência de Dados:** O número de pontos de rede, metragem de cabos e portas de patch panel definidos nas seções 1, 2, 3 e 4 deve coincidir com precisão matemática na seção 6 (Cálculo Monetário).
4. **Git:** Sempre registrar commits semânticos (`docs:`, `feat:`, `chore:`, etc.) e manter a branch `main` sincronizada com o repositório remoto.
