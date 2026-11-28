# Projeto de Cabeamento Estruturado (2026.2)
**Universidade Federal do Maranhão (UFMA)**  
**Curso:** Engenharia da Computação  
**Disciplina:** Redes de Computadores e Comunicação de Dados  
**Professor:** Msc. Cláudio Aroucha  

---

## 1. Visão Geral e Requisitos do Trabalho

- **Objetivo:** Projetar o cabeamento estruturado para uma **edificação comercial de médio porte**, escolhida pelo próprio grupo.
- **Formato da Apresentação:** Duração de **15 minutos**.
- **Entrega do Trabalho:** Arquivo em formato **PDF via SIGAA**.
- **Normas ABNT Obrigatórias:**
  - **ABNT NBR 14565:2025** — *Cabeamento estruturado para edifícios comerciais*.
  - **ABNT NBR 16415:2021** — *Caminhos e espaços para cabeamento estruturado*.
- **Obrigatoriedade:** Incluir **referências bibliográficas no formato ABNT** ao final do relatório e dos slides.

---

## 2. Cronograma de Datas Críticas

| Atividade | Data | Observação |
| :--- | :--- | :--- |
| **Entrega do Projeto (PDF via SIGAA)** | **06/12/2026** | Dia que antecede a apresentação |
| **Apresentação em Sala** | **07/12/2026** | 15 minutos por equipe |

---

## 3. Estrutura Obrigatória do Documento

O relatório do projeto deve conter rigorosamente as 7 seções a seguir:

```
1. Contextualização do estudo de caso
2. Elementos funcionais
3. Interconexão e hierarquia dos subsistemas
4. Localização dos elementos funcionais
5. Projeto BIM do estudo de caso
6. Cálculo monetário dos materiais escolhidos para a implementação
7. Considerações finais
+ Referências Bibliográficas (Normas ABNT)
```

### Detalhamento Seção por Seção:

#### 1. Contextualização do Estudo de Caso
- **Descrição da empresa/edificação:** Tipo de negócio (ex: clínica médica, agência de publicidade, escritório de advocacia, hub financeiro, coworking, etc.).
- **Características do prédio:** Número de pavimentos (geralmente 2 a 3 andares para médio porte), área útil por pavimento ($m^2$), layout arquitetônico.
- **Perfil dos usuários:** Quantidade de colaboradores, setores da empresa (Administração, TI, Vendas, RH, Diretoria, etc.), densidade de pontos por área de trabalho.
- **Demandas de rede:** Tráfego esperado, voz sobre IP (VoIP), câmeras de segurança (CFTV/PoE), pontos de acesso Wi-Fi (AP), servidores locais versus nuvem.

#### 2. Elementos Funcionais
De acordo com a norma NBR 14565, mapear e descrever cada um dos componentes:
- **Área de Trabalho (WA - Work Area):** Equipamentos terminais, patch cords de estação, tomadas de telecomunicações (TO - RJ-45 fêmea).
- **Cabeamento Horizontal (Horizontal Cabling):** Cabos que ligam o TR às tomadas de telecomunicações (cabos de par trançado U/UTP ou F/UTP Cat 6 ou Cat 6A). Respeitar o limite de 90m de canal fixo + 10m de cordões (máximo 100m no canal).
- **Armário de Telecomunicações (TR - Telecommunications Room):** Racks de piso ou parede em cada andar, patch panels, organizadores de cabos, switches de acesso.
- **Cabeamento de Backbone (Subsistema de Distribuição Principal):** Interligação entre a Sala de Equipamentos (ER) e as Salas de Telecomunicações (TRs). Pode ser cabo multipar ou fibra óptica (monomodo OS2 ou multimodo OM3/OM4).
- **Sala de Equipamentos (ER - Equipment Room):** Localização do Main Cross-Connect (MC / distribuidor de campus/edifício), servidores principais, core switch, firewalls.
- **Entrada de Facilidades (EF - Entrance Facilities):** Ponto de demarcação com as operadoras de telecomunicações (provedores de Internet/PSTN), tubulações de entrada e proteção contra surtos elétricos.

#### 3. Interconexão e Hierarquia dos Subsistemas
- **Topologia:** Estrela hierárquica (Hierarchical Star Topology), padrão exigido pelas normas.
- **Distribuidores:**
  - **CD (Campus Distributor) / BD (Building Distributor):** Distribuidor Geral / Edifício (MC).
  - **FD (Floor Distributor):** Distribuidor de Andar (HC / TR).
- **Métodos de conexão:** Interconexão direta (*Interconnect*) vs. Conexão cruzada (*Cross-connect*) com patch panels.
- **Diagrama Unifilar / Lógico de Interconexão:** Ilustração clara de como os links partem da ER para os TRs e dos TRs para os pontos de rede nos pavimentos.

#### 4. Localização dos Elementos Funcionais e Caminhos
Com base na **ABNT NBR 16415:2021**:
- **Critérios de posicionamento:** Localização centralizada das TRs nos pavimentos para garantir que nenhum cabo horizontal exceda 90 metros.
- **Caminhos e Infraestrutura:** Eletrocalhas, leitos de cabos, canaletas de piso/parede, eletrodutos e shafts verticais de telecomunicação.
- **Espaçamento e interferência:** Separação adequada entre circuitos elétricos de potência e cabos de dados para mitigar EMI (Interferência Eletromagnética).
- **Segurança física e ambiental:** Ventilação/ar-condicionado, controle de acesso e iluminação nas salas técnicas (ER e TR).

#### 5. Projeto BIM do Estudo de Caso
- Representação gráfica tridimensional/paramétrica da edificação utilizando ferramentas BIM (como Autodesk Revit, ou compatível/visualização IFC).
- Modelagem de:
  - Traçado de eletrocalhas e caminhos de cabos.
  - Posição dos racks (ER e TRs).
  - Distribuição das caixas de tomada e espelhos nas áreas de trabalho.
  - Vistas 3D, cortes e plantas baixas com a tubulação e cabeamento modelados.

#### 6. Cálculo Monetário dos Materiais (Orçamento / BOM)
Tabela detalhada de quantitativos e custos (Bill of Materials):
- **Cabos:** Metragem total de cabo UTP Cat 6/6A (caixas de 305m) + sobras técnicas (15% a 20%), cabos de fibra óptica para o backbone.
- **Conectividade passiva:** Keystone jacks RJ-45, espelhos de tomada, patch panels (24 ou 48 portas), guias de cabos horizontais e verticais, patch cords (0,5m, 1,5m, 2,5m), distribuidores ópticos (DIOs), acopladores e cordões ópticos.
- **Infraestrutura física:** Racks 19" (ex: 42U para ER, 12U/24U para TRs), calhas de tomadas elétricas PDU, bandejas, eletrocalhas perfuradas, curvas, conexões, parafusos porca-gaiola.
- **Alimentação ininterrupta:** Nobreaks (UPS) senoidais para os racks.
- **Resumo Financeiro:** Subtotal por categoria e custo total de insumos passivos (e opcionalmente ativos e mão de obra de conectorização/certificação).

#### 7. Considerações Finais
- Resumo do projeto técnico e viabilidade de implantação.
- Conformidade com as normas ABNT vigentes.
- Capacidade de expansão futura (escalabilidade, folga recomendada de 20% a 30% em portas e infraestrutura).
- Conclusão sobre os aprendizados adquiridos no desenvolvimento do projeto.

---

## 4. Relação de Equipes da Turma

- **Equipe 1:** Ana Patrícia, Anderson e Rodrigo
- **Equipe 2:** Isabel, Marcos Brandão e Rafael Igor
- **Equipe 3:** Wendel, Pedro Gabriel e Erika
- **Equipe 4:** Matheus Alexsander, Emanoel e Gabriel Gama
- **Equipe 5:** João Marcos, Ronaldy Costa e Jeane
- **Equipe 6:** Alexsander, Adriano e Antonio Claudino
- **Equipe 7:** Krislayne, Pedro Victor e Samara
- **Equipe 8:** Kauane, Rhuã e Thalita
- **Equipe 9:** Jhones, Alexsandro e Rafael Freitas
- **Equipe 10:** Ronaldy Lima, Luã e Felipe Almada
