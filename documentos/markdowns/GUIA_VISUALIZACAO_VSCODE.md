# Guia Prático de Visualização no VS Code e Compilação do Relatório

Este guia orienta como visualizar o relatório técnico em **LaTeX** em tempo real no VS Code ou no Overleaf, e como visualizar o modelo **BIM 3D** no navegador.

---

## 1. Visualização em Tempo Real no VS Code (LaTeX Workshop)

Para acompanhar o PDF lado a lado enquanto edita os arquivos LaTeX:

### Passo 1: Instalar a Extensão no VS Code
1. No VS Code, abra a aba de **Extensões** (`Ctrl + Shift + X`).
2. Digite na busca: **LaTeX Workshop** (autor: *James-Yu*).
3. Clique em **Instalar**.

### Passo 2: Instalar o Compilador LaTeX no Windows (MiKTeX)
O LaTeX Workshop utiliza um compilador local para transformar os arquivos `.tex` em PDF. Se você ainda não possui o compilador instalado no Windows, basta abrir o terminal do PowerShell e executar o comando abaixo:

```powershell
winget install MiKTeX.MiKTeX
```

*(O MiKTeX faz a instalação silenciosa e baixa automaticamente quaisquer pacotes que forem necessários durante a primeira compilação).*

### Passo 3: Abrir e Visualizar o PDF
1. Abra o arquivo [relatorio_latex/main.tex](file:///C:/Users/ronal/OneDrive/Área%20de%20Trabalho/projeto_redes/relatorio_latex/main.tex) no VS Code.
2. Na barra lateral esquerda do VS Code, clique no ícone do **TeX**.
3. Clique em **View LaTeX PDF** $\rightarrow$ **View in VSCode tab**.
4. Pronto! O documento PDF abrirá em uma aba ao lado. Toda vez que você salvar (`Ctrl + S`) qualquer arquivo `.tex` da pasta `capitulos/`, o PDF atualizará automaticamente em tempo real!

---

## 2. Alternativa em Nuvem: Compilação Imediata no Overleaf (Sem Instalar Nada)

Caso você prefira não instalar o MiKTeX na sua máquina:
1. Compacte a pasta `relatorio_latex` em um arquivo `.zip`.
2. Acesse o site [https://www.overleaf.com/](https://www.overleaf.com/) (gratuito).
3. Clique no botão verde **"New Project"** $\rightarrow$ **"Upload Project"**.
4. Arraste o arquivo `.zip`.
5. O Overleaf compilará o relatório com todas as imagens, sumário e referências em 2 segundos, permitindo que você visualize e baixe o PDF pronto com um clique.

---

## 3. Visualização do Modelo BIM 3D no Navegador (Autodesk Viewer)

O projeto inclui o arquivo BIM padronizado ISO 16739 aberto:
📁 [bim/clinica_cabeamento.ifc](file:///C:/Users/ronal/OneDrive/Área%20de%20Trabalho/projeto_redes/bim/clinica_cabeamento.ifc)

Para interagir com o modelo tridimensional:
1. Acesse o [Autodesk Viewer](https://viewer.autodesk.com/) no seu navegador.
2. Faça login gratuito (com sua conta Google ou Autodesk).
3. Clique em **"Upload new file"** e envie o arquivo `clinica_cabeamento.ifc`.
4. Você poderá girar o prédio em 3D, visualizar a passagem das eletrocalhas no entreforro, inspecionar os racks 42U e 24U nas salas ER e TR e tirar capturas de tela adicionais se desejar.

---

## 4. Checklist de Conformidade com a Ementa do Professor Cláudio Aroucha

- [x] **1. Contextualização do estudo de caso:** Capítulo 1 (`01_contextualizacao.tex`) descreve a Clínica Médica CliniRede (2 pavimentos, 480 m², 69 pontos de rede mapeados, serviços médicos, PEP, exames USG/ECG, VoIP, CFTV PoE e Wi-Fi).
- [x] **2. Elementos funcionais:** Capítulo 2 (`02_elementos_funcionais.tex`) detalha Áreas de Trabalho (WA), Cabeamento Horizontal Cat6 LSZH, TR 24U, Backbone OM3 6F + Cat6A redundante, ER 42U e Entrada de Facilidades (EF).
- [x] **3. Interconexão e hierarquia dos subsistemas:** Capítulo 3 (`03_interconexao_hierarquia.tex`) apresenta a topologia estrela hierárquica (BD na ER $\leftrightarrow$ FD no TR), conexão cruzada (*cross-connect*), padrão de pinagem T568A e diagrama de hierarquia.
- [x] **4. Localização dos elementos funcionais e caminhos:** Capítulo 4 (`04_localizacao_caminhos.tex`) estabelece o dimensionamento de salas técnicas, cálculo matemático da taxa de ocupação da eletrocalha (20,35% $\le$ 40% da NBR 16415 Anexo B), shaft vertical e selagem corta-fogo *firestop* (Anexos C e D).
- [x] **5. Projeto BIM do estudo de caso:** Capítulo 5 (`05_projeto_bim.tex`), plantas baixas 2D em alta resolução e arquivo aberto IFC4 em `bim/clinica_cabeamento.ifc`.
- [x] **6. Cálculo monetário dos materiais e mão de obra:** Capítulo 6 (`06_calculo_monetario.tex`) e planilha detalhada em `orcamento/planilha_materiais_e_mao_de_obra.md` com R$ 37.581,00 em materiais e R$ 14.685,00 em serviços especializados (incluindo Certificação Fluke Networks ponto a ponto conforme NBR 14565 Seção 7).
- [x] **7. Considerações finais:** Capítulo 7 (`07_consideracoes_finais.tex`) aborda a conformidade normativa, expectativa de vida útil superior a 15 anos, escalabilidade e viabilidade econômica.
- [x] **Referências Bibliográficas:** Arquivo `referencias.bib` formatado no padrão ABNT com citação das normas NBR 14565:2025 e NBR 16415:2021.
- [x] **Apresentação de 15 Minutos:** Slides em `apresentacao/slides_apresentacao_15min.md` e roteiro cronometrado minuto a minuto em `apresentacao/roteiro_de_fala_equipe10.md` dividindo as falas entre Ronaldy Lima França, Luã Coimbra Santiago Saunders e Felipe Augusto Sousa de Almada.
