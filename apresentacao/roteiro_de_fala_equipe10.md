# Roteiro de Fala Cronometrado — Apresentação de 15 Minutos
**Equipe 10:** Ronaldy Lima França, Luã Coimbra Santiago Saunders e Felipe Augusto Sousa de Almada  
**Disciplina:** Redes de Computadores e Comunicação de Dados — UFMA  
**Professor:** Msc. Cláudio Aroucha  
**Data:** 07 de Dezembro de 2026  

---

## Divisão do Tempo

| Integrante | Minutos | Slides | Tema |
| :--- | :---: | :---: | :--- |
| **Ronaldy Lima França** | 00:00 – 05:00 | 1 a 4 | Abertura, contexto, normas e pontos |
| **Luã Coimbra Santiago Saunders** | 05:00 – 10:00 | 5 a 8 | Hierarquia, caminhos, salas técnicas e BIM |
| **Felipe Augusto Sousa de Almada** | 10:00 – 14:00 | 9 a 12 | Orçamento e considerações finais |
| **Toda a equipe** | 14:00 – 15:00 | 13 | Referências e perguntas |

---

## Roteiro

### Parte 1: Ronaldy (00:00 – 05:00)

**[Slide 1 | 00:00 – 00:40]**  
> *"Bom dia, professor Cláudio e colegas. Somos a Equipe 10: eu, Ronaldy, o Luã e o Felipe. Vamos apresentar o projeto de cabeamento estruturado da Clínica Médica CliniRede, baseado na NBR 14565 de 2025 e na NBR 16415 de 2021."*

**[Slide 2 | 00:40 – 01:50]**  
> *"O estudo de caso é uma clínica hipotética de dois pavimentos, 20 por 12 metros, ou seja, 240 m² por andar e 480 m² no total. Ela tem consultórios, ultrassom, ECG e coleta. A rede precisa atender prontuário eletrônico e imagens DICOM com sigilo da LGPD, VoIP, câmeras PoE — que colocamos só em áreas comuns, para preservar a privacidade dos pacientes — e Wi-Fi 6 com rede separada para visitantes."*

**[Slide 3 | 01:50 – 03:20]**  
> *"Da NBR 14565 usamos a definição dos elementos funcionais, a estrutura hierárquica, os modelos de interconexão, a exigência de duas tomadas por área de trabalho e o limite de 90 metros de cabo horizontal. Da NBR 16415 usamos os requisitos das salas técnicas — como a porta mínima de 1 metro —, o limite de 40% de ocupação do Anexo B, a tabela de shafts do Anexo C e a selagem corta-fogo do Anexo D."*

**[Slide 4 | 03:20 – 05:00]**  
> *"São 69 pontos Cat6: 33 no térreo e 36 no primeiro andar. Cada posto de trabalho tem duas tomadas, e câmeras e access points têm uma cada. Todo ponto tem identificação permanente, como T-PP1-05: térreo, patch panel 1, porta 5 — a mesma etiqueta na tomada e no painel. Passo para o Luã."*

---

### Parte 2: Luã (05:00 – 10:00)

**[Slide 5 | 05:00 – 06:20]**  
> *"Obrigado, Ronaldy. No térreo, a sala de equipamentos tem o distribuidor de edifício e, no mesmo rack, o distribuidor de piso do térreo — a norma permite essa combinação. No primeiro andar fica o distribuidor de piso, na sala de telecomunicações. O backbone sobe pelo shaft com 6 fibras OM3, para 10 gigabits, e quatro cabos Cat6A de contingência. Nos racks usamos interconexão, que a NBR 14565 admite em 5.4.3: com 33 e 36 pontos por rack, a conexão cruzada só acrescentaria painéis. Toda terminação é em T568A, um único padrão de ponta a ponta."*

**[Slide 6 | 06:20 – 07:40]**  
> *"A eletrocalha de 100 por 50 milímetros corre no corredor. Pela fórmula do Anexo B, ela comporta até 70 cabos de 6 milímetros. O trecho mais carregado, a entrada da TR, tem 36 cabos: 20,35% de ocupação, metade do limite de 40%. As derivações em eletroduto de 25 milímetros levam no máximo 4 cabos, quando o limite é 6."*

**[Slide 7 | 07:40 – 08:50]**  
> *"As salas técnicas têm 3,5 por 4,5 metros, porta de 1 metro por 2,10, altura livre de 3,35 metros, 500 lux, piso antiestático e climatização própria. Os racks têm quase 2 metros livres na frente e atrás, contra o mínimo de 0,90. Pela tabela C.1, até 600 m² são recomendados dois shafts de 200 por 600 milímetros, e é o que projetamos, dentro das salas, com selagem corta-fogo nas lajes."*

**[Slide 8 | 08:50 – 10:00]**  
> *"O projeto BIM está em IFC4, formato aberto, e foi validado sem erros. Cada tomada é um objeto com sua identificação e o comprimento do enlace. As plantas, a vista 3D e a tabela de enlaces saem do mesmo modelo, então são sempre coerentes. O maior enlace tem 26,2 metros, bem abaixo dos 90. Passo para o Felipe."*

---

### Parte 3: Felipe (10:00 – 14:00)

**[Slide 9 | 10:00 – 11:15]**  
> *"Obrigado, Luã. As quantidades vieram do modelo: a soma dos 69 enlaces é 1.373 metros; com 10% de perda, são 5 caixas de cabo Cat6 LSZH. Incluímos também os equipamentos ativos que fazem a rede funcionar: dois switches de 48 portas PoE+ com uplink 10G, o firewall, quatro access points Wi-Fi 6, oito câmeras e o gravador. Os materiais somam R$ 79 mil, dos quais 31 mil são ativos. Cerca de 71% do valor tem fonte identificada — lojas nacionais e a tabela SINAPI para a eletrocalha —, listada no relatório."*

**[Slide 10 | 11:15 – 12:30]**  
> *"A mão de obra soma R$ 16.340,00 e inclui a configuração dos ativos, a certificação dos 73 enlaces metálicos conforme a Seção 7 e o Anexo A da NBR 14565, o ensaio das fibras, a documentação as-built e a ART. Computadores, telefones, servidores, licenças e obras civis ficam fora."*

**[Slide 11 | 12:30 – 13:15]**  
> *"O total é de R$ 94.970,82, cerca de R$ 1.376 por ponto com a rede pronta para uso. Olhando só o cabeamento e a infraestrutura passiva, são cerca de R$ 890 por ponto certificado."*

**[Slide 12 | 13:15 – 14:00]**  
> *"Em resumo, verificamos cada requisito das duas normas, e a instalação fica com folga: 28% das portas livres, espaço para mais 34 cabos na eletrocalha e um shaft inteiro de reserva. Obrigado pela atenção."*

---

### Parte 4: Equipe (14:00 – 15:00)

**[Slide 13]**  
> *"Estas são as referências no padrão ABNT. Ficamos à disposição para perguntas."*
