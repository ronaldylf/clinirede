# Roteiro de Fala Cronometrado — Apresentação de 15 Minutos
**Equipe 10:** Ronaldy Lima França, Luã Coimbra Santiago Saunders e Felipe Augusto Sousa de Almada  
**Disciplina:** Redes de Computadores e Comunicação de Dados — UFMA  
**Professor:** Msc. Cláudio Aroucha  
**Data:** 07 de Dezembro de 2026  

---

## Estrutura e Divisão do Tempo (15 Minutos)

| Integrante | Minutos | Slides Cobertos | Foco Temático Principal |
| :--- | :---: | :---: | :--- |
| **Ronaldy Lima França** | 00:00 -- 05:00 (5 min) | Slides 1 a 4 | Abertura, Contexto da Clínica, Normas ABNT e Elementos Funcionais |
| **Luã Coimbra Santiago Saunders** | 05:00 -- 10:00 (5 min) | Slides 5 a 8 | Topologia Estrela, Backbone OM3/Cat6A, Caminhos NBR 16415 e Projeto BIM |
| **Felipe Augusto Sousa de Almada** | 10:00 -- 14:00 (4 min) | Slides 9 a 12 | Orçamento de Materiais e Mão de Obra, Certificação Fluke e Considerações |
| **Toda a Equipe** | 14:00 -- 15:00 (1 min) | Slide 13 | Referências ABNT e Abertura para Perguntas do Professor |

---

## 🎙️ Roteiro Detalhado de Fala

### Parte 1: Ronaldy Lima França (Minutos 00:00 até 05:00)

**[Slide 1 - Capa | 00:00 - 00:45]**  
> *"Bom dia, Professor Cláudio e colegas de turma. Nós somos a Equipe 10, composta por mim, Ronaldy Lima França, pelo Luã Coimbra e pelo Felipe Augusto. Hoje temos a satisfação de apresentar o projeto executivo de infraestrutura de telecomunicações e cabeamento estruturado da Clínica Médica CliniRede, desenvolvido com base rigorosa nas normas brasileiras vigentes."*

**[Slide 2 - Contextualização | 00:45 - 02:00]**  
> *"O nosso estudo de caso é uma edificação comercial de médio porte com dois pavimentos, totalizando 480 m² de área construída. Trata-se de uma clínica médica focada em consultas ambulatoriais e exames rápidos, como Ultrassom, ECG e análises laboratoriais. Do ponto de vista de telecomunicações, essa atividade médica impõe requisitos críticos: tráfego ininterrupto de Prontuários Eletrônicos em conformidade com a LGPD, imagens médicas leves no padrão DICOM, telefonia VoIP em todos os consultórios, além de câmeras de segurança CFTV alimentadas por PoE e cobertura Wi-Fi 6 segura."*

**[Slide 3 - Normas Técnicas Mandatórias | 02:00 - 03:30]**  
> *"Todo o projeto foi concebido estritamente sob duas normas fundamentais da ABNT: a NBR 14565 versão 2025, que dita a estrutura hierárquica e o cabeamento Categoria 6 com capa LSZH (retardante a chamas e sem fumaça tóxica, essencial em ambientes hospitalares); e a NBR 16415 versão 2021, que rege as dimensões das salas técnicas, a taxa de ocupação de eletrocalhas limitada a 40%, o shaft vertical com selagem corta-fogo e o afastamento de 20 cm da rede elétrica."*

**[Slide 4 - Elementos Funcionais e Quantitativo | 03:30 - 05:00]**  
> *"Dimensionamos no total 69 pontos de rede Categoria 6: 33 pontos no pavimento térreo e 36 pontos no primeiro pavimento. Cada área de trabalho conta com no mínimo duas tomadas RJ-45 com conectores Keystone fêmea banhados a ouro 50 micro-polegadas conectorizados no padrão T568A. Agora passo a palavra ao Luã, que detalhará a interconexão e os caminhos físicos."*

---

### Parte 2: Luã (Minutos 05:00 até 10:00)

**[Slide 5 - Interconexão e Hierarquia dos Subsistemas | 05:00 - 06:15]**  
> *"Obrigado, Ronaldy. A nossa arquitetura adota a topologia estrela hierárquica. No térreo, temos a Sala de Equipamentos (ER) abrigando o Distribuidor de Edifício (BD/MC) com o Core Switch e servidores locais. No primeiro pavimento, temos a Sala de Telecomunicações (TR) com o Distribuidor de Piso (FD). A interligação entre elas é feita por um Backbone Híbrido Redundante: o link principal é composto por cabo óptico multimodo OM3 de 6 fibras, suportando 10 Gbps a até 300 metros, complementado por 4 lances de cobre Categoria 6A para contingência imediata. Adotamos o método de Conexão Cruzada com patch panels para proteger os switches contra desgaste mecânico."*

**[Slide 6 - Caminhos e Ocupação de Eletrocalhas | 06:15 - 07:45]**  
> *"No entreforro, utilizamos eletrocalhas perfuradas galvanizadas a fogo de 100 por 50 mm. Realizamos o cálculo matemático conforme o Anexo B da NBR 16415: no trecho mais crítico do primeiro andar, com 36 cabos convergindo, a área transversal dos cabos é de 1.017 mm², enquanto a eletrocalha oferece 5.000 mm². Isso resulta em uma taxa de ocupação real de apenas 20,35%, muito abaixo do teto normativo de 40%. Isso significa que a clínica possui quase 80% de capacidade livre para expansões futuras."*

**[Slide 7 - Salas Técnicas e Prumada Vertical (Shaft) | 07:45 - 08:45]**  
> *"A Sala ER do térreo possui 6 m² com controle de temperatura 24/7 entre 18 e 24 °C, abrigando um rack fechado de 42U e nobreak senoidal de 3 kVA com 45 minutos de autonomia. A Sala TR possui 4 m² com rack 24U. Ambas as salas são alinhadas verticalmente através de um shaft exclusivo de 400 por 200 mm. Na passagem entre as lajes, aplicamos selagem corta-fogo (firestop) intumescente com tempo de resistência de 120 minutos, conforme o Anexo D da NBR 16415, impedindo a passagem de fogo e gases tóxicos entre os pavimentos."*

**[Slide 8 - Projeto BIM e Plantas Baixas | 08:45 - 10:00]**  
> *"Para a representação gráfica e de engenharia, geramos as plantas baixas em alta resolução com a rota das eletrocalhas e a posição de cada tomada. Além disso, modelamos a edificação no formato aberto internacional ISO 16739 (IFC4), disponibilizado no arquivo clinica_cabeamento.ifc. Esse arquivo pode ser aberto no Autodesk Viewer gratuito diretamente no navegador, permitindo visualização tridimensional e cortes em 3D. Passo agora para o Felipe apresentar a análise orçamentária e as conclusões."*

---

### Parte 3: Felipe Augusto Sousa de Almada (Minutos 10:00 até 14:00)

**[Slide 9 - Orçamento de Materiais e Equipamentos | 10:00 - 11:15]**  
> *"Obrigado, Luã. Para a composição do orçamento, utilizamos cotações reais de mercado com marcas líderes como Furukawa, Legrand e APC. O investimento em materiais totalizou R$ 37.581,00, englobando 8 caixas de cabo Cat6 LSZH (com folga técnica de 20%), cabo óptico OM3, conectores Keystone, 4 patch panels de 24 portas, eletrocalhas galvanizadas, gabinetes de rack 42U e 24U e os dois nobreaks senoidais."*

**[Slide 10 - Orçamento de Mão de Obra e Certificação Fluke | 11:15 - 12:30]**  
> *"Atendendo rigorosamente à instrução do Professor Cláudio de incluir a mão de obra especializada, orçamos a montagem de infraestrutura, lançamento de cabos, conectorização e fusões ópticas em R$ 14.685,00. Destacamos aqui um ponto essencial: a inclusão da Certificação Fluke Networks ponto a ponto, conforme exige a Seção 7 da NBR 14565. Testaremos com scanner calibrado nível IIIe todos os 69 pontos para emissão de laudo técnico de conformidade de diafonia e perda de retorno, além da emissão de ART junto ao CREA."*

**[Slide 11 - Consolidação Financeira | 12:30 - 13:15]**  
> *"Somando materiais (71,9%) e mão de obra especializada com certificação (28,1%), o investimento global do projeto é de R$ 52.266,00. Isso equivale a um custo médio de R$ 757,48 por ponto de rede 100% instalado, identificado e certificado com laudo. É um valor extremamente competitivo para o setor médico comercial."*

**[Slide 12 - Considerações Finais | 13:15 - 14:00]**  
> *"Em resumo, a Clínica CliniRede possui uma infraestrutura 100% aderente às normas ABNT, com segurança humana garantida por cabos LSZH e barreiras firestop, alta disponibilidade com nobreaks senoidais e vida útil projetada para mais de 15 anos. Agradecemos a todos pela atenção."*

---

### Parte 4: Equipe Conjunta (Minutos 14:00 até 15:00)

**[Slide 13 - Referências e Perguntas | 14:00 - 15:00]**  
> *"Aqui estão as nossas referências no padrão ABNT. Estamos abertos e à inteira disposição do Professor Cláudio Aroucha para perguntas e considerações sobre o projeto. Muito obrigado!"*
