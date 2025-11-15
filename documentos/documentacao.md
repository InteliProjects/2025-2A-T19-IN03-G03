# Documentação Modelo Preditivo - Inteli

## Modelo Preditivo: TRACK VISION

### Grupo EtaNóis

* <a href="https://www.linkedin.com/in/guilherme-hassenpflug-644ba4342/">Guilherme Hassenpflug</a>
* <a href="https://www.linkedin.com/in/leonardo-lameda/">Leonardo Nicoli Lameda</a>
* <a href="https://www.linkedin.com/in/livianegrini/">Lívia de Souza Negrini</a>
* <a href="https://www.linkedin.com/in/matheusferreiradasilva-/">Matheus Ferreira da Silva</a>
* <a href="https://www.linkedin.com/in/rafael-figueiredo-campos-72131735b/">Rafael Figueiredo Campos</a>
* <a href="https://www.linkedin.com/in/raianearaujobrandao/">Raiane Araujo Brandão</a>
* <a href="https://www.linkedin.com/in/sofia-arone/">Sofia Della Zuana Arone</a>

## Sumário

[1. Introdução](#c1)

[2. Objetivos e Justificativa](#c2)

[3. Metodologia](#c3)

[4. Desenvolvimento e Resultados](#c4)

[5. Conclusões e Recomendações](#c5)

[6. Referências](#c6)

[Anexos](#attachments)

## <a name="c1"></a>1. Introdução

  O transporte rodoviário inbound é essencial para o fornecimento das usinas e fazendas da Atvos Agroindustrial Participações S.A., porém enfrenta grandes diferenças sazonais de preços que afetam diretamente os gastos com logística. Essas flutuações são afetadas por elementos como a demanda por transportadores, competição com outros setores e variáveis externas, como: clima, safra e custo dos combustíveis.

  Para lidar com esse desafio, será criado um modelo preditivo que poderá calcular o valor unitário do frete (R$/tonelada) para períodos futuros de 6 a 12 meses, levando em conta a sazonalidade, a demanda de corretivos e o estoque ideal nas unidades. A solução ajudará a identificar os períodos de maior custo, otimizar a contratação de fretes e reduzir as despesas logísticas, aumentando a eficiência e a competitividade da Atvos.

## <a name="c2"></a>2. Objetivos e Justificativa
# Seções para Desenvolvimento - Objetivos e Justificativa

## 2.1 Objetivos

### Objetivos Gerais
A Atvos Agroindustrial busca otimizar seus custos operacionais no transporte rodoviário inbound, que é essencial para o fornecimento de suas usinas e fazendas. O objetivo principal é reduzir as despesas logísticas através de maior previsibilidade e planejamento estratégico dos custos de frete, aumentando assim a eficiência operacional e a competitividade no mercado agroindustrial.

### Objetivos Específicos
- **Prever custos de frete**: Desenvolver capacidade preditiva para calcular o valor unitário do frete (R$/tonelada) com antecedência de 6 a 12 meses
- **Identificar padrões sazonais**: Mapear e compreender as flutuações sazonais de preços no transporte rodoviário para melhor planejamento
- **Otimizar contratação**: Determinar os períodos ideais para contratação de fretes, evitando picos de custos
- **Integrar variáveis estratégicas**: Considerar sazonalidade, demanda de corretivos e níveis de estoque ideal nas unidades
- **Otimizar gestão de estoque**: Determinar quando reduzir estoques em períodos de frete barato e aumentar estoques em períodos de alta demanda/custo de frete
- **Reduzir custos logísticos**: Diminuir gastos com transporte através de decisões mais informadas e estratégicas

---

## 2.2 Proposta de solução

### Descrição da Solução
O projeto é um modelo preditivo baseado em Machine Learning que utiliza dados históricos de fretes, variáveis climáticas, sazonalidade agrícola e indicadores econômicos para prever o valor unitário do frete rodoviário (R$/tonelada) com antecedência de 6 a 12 meses. A solução integra múltiplas fontes de dados para fornecer previsões precisas e confiáveis.

### Como o Modelo Resolve o Problema
- **Análise preditiva avançada**: Utiliza algoritmos de Machine Learning para identificar padrões complexos nos dados históricos de CTe (Conhecimento de Transporte eletrônico)
- **Integração de variáveis externas**: Incorpora dados climáticos, safras e preços de combustíveis
- **Planejamento estratégico**: Permite à Atvos antecipar períodos de alta nos custos de frete e planejar contratações em momentos mais favoráveis



---

## 2.3 Justificativa

### Defesa da Proposta
O modelo preditivo representa uma solução inovadora e necessária para os desafios logísticos da Atvos. Com o transporte rodoviário sendo fundamental para as operações da empresa, as flutuações imprevistas de preços geram impactos significativos no orçamento e planejamento. A capacidade de prever esses custos com 6-12 meses de antecedência transforma a gestão logística de reativa em proativa, permitindo decisões estratégicas fundamentadas em dados.

### Potenciais e Benefícios
- **Redução de custos**: Possibilidade de economia significativa através de contratações em períodos de menor custo
- **Gestão inteligente de estoque**: Otimização dos níveis de estoque baseada em previsões de frete, maximizando transporte em períodos de custo baixo e reduzindo transporte em períodos caros através do uso de estoques
- **Aproveitamento de ciclos de mercado**: Exploração estratégica dos períodos de baixa demanda no mercado de transporte (abundância de caminhoneiros = preços menores) para maximizar transporte
- **Melhoria no planejamento**: Orçamentos mais precisos e planejamento estratégico mais efetivo
- **Vantagem competitiva**: Diferenciação no mercado através de maior eficiência operacional
- **Gestão de riscos**: Redução da exposição a flutuações inesperadas de preços
- **Otimização de recursos**: Melhor alocação de capital e recursos logísticos
- **Escalabilidade**: Modelo aplicável a diferentes rotas e tipos de carga da Atvos

### Diferenciais da Solução
- **Abordagem holística**: Integra múltiplas variáveis (climáticas, econômicas, sazonais) em um único modelo
- **Horizonte temporal estratégico**: Previsões de 6-12 meses permitem planejamento de médio prazo
- **Personalização para o agronegócio**: Modelo específico para as particularidades do setor agroindustrial
- **Base de dados robusta**: Utilização de dados históricos reais da Atvos (CTe, rotas, volumes)
- **Metodologia científica**: Aplicação do framework CRISP-DM garante rigor metodológico


### Impacto Esperado
A implementação do modelo preditivo posicionará a Atvos como referência em gestão logística preditiva no agronegócio, gerando economia através de:

- **Otimização de contratos de frete**: Maximização de transporte em períodos de baixa demanda/preços menores
- **Gestão estratégica de estoque**: Transporte intensivo durante períodos de frete barato, acumulando estoques para usar em períodos de alta demanda/custos elevados
- **Exploração de ciclos de mercado**: Aproveitamento dos períodos onde há abundância de transportadores e baixa demanda geral para maximizar movimentação

Além disso, proporcionará maior previsibilidade financeira, melhor relacionamento com fornecedores de transporte e capacidade de resposta mais ágil às mudanças do mercado, fortalecendo a posição competitiva da empresa no setor agroindustrial.



## <a name="c3"></a>3. Metodologia

  Esta seção apresenta a metodologia CRISP-DM (Cross Industry Standard Process for Data Mining), que significa Processo Padrão Intersetorial para Mineração de Dados. Trata-se de uma abordagem estruturada e amplamente reconhecida para condução de projetos de ciência de dados, aplicável em diferentes setores por sua padronização e flexibilidade. O CRISP-DM orienta o desenvolvimento por meio de seis fases principais: compreensão do negócio, compreensão dos dados, preparação dos dados, modelagem, avaliação e implantação. Essas etapas, sequenciais e iterativas, permitem que o projeto seja planejado e executado de forma organizada, garantindo alinhamento entre objetivos estratégicos e resultados obtidos, além de reduzir riscos e potencializar o valor extraído dos dados (Udacity, 2025; Data Science PM, 2025).

### 1. Business Understanding:

  A fase de Business Understanding corresponde à primeira etapa do framework CRISP-DM e tem como foco alinhar os objetivos estratégicos da organização com as soluções de análise de dados a serem desenvolvidas. Antes de qualquer processo técnico, é essencial compreender de forma clara quais problemas de negócio precisam ser resolvidos e como a modelagem preditiva pode apoiar a tomada de decisão (Han; Kamber; Pei, 2012).

  Nesse momento, a equipe busca traduzir os desafios organizacionais em objetivos analíticos, estabelecendo critérios de sucesso mensuráveis. Isso envolve:

- Identificação dos objetivos de negócio: entender quais metas a empresa pretende atingir (ex: otimização de processos, redução de custos, aumento de produtividade e mitigação de riscos) (Pisano, 2019).

- Definição do problema analítico: transformar questões de negócio em problemas que possam ser abordados por técnicas de análise de dados e modelagem estatística.

- Estabelecimento de métricas de sucesso: determinar quais indicadores serão utilizados para avaliar a efetividade do modelo em relação ao impacto no negócio.

- Levantamento de restrições e premissas: considerar fatores legais, éticos, tecnológicos e operacionais que possam limitar ou direcionar a solução (Schein, 2022).

  No contexto da Atvos, essa etapa é crucial para garantir que o uso de dados e modelos preditivos esteja diretamente alinhado às prioridades da companhia, como o controle de custos operacionais e maior previsibilidade nos custos de frete. Ao compreender profundamente o negócio, cria-se uma base sólida que orienta todas as etapas seguintes, assegurando que os resultados obtidos tenham relevância prática e estratégica.

---

### 2. Data Understanding:

  A compreensão dos dados (Data Understanding) é a fase inicial e crucial no processo de mineração de dados, como na metodologia CRISP-DM. Seu objetivo é explorar e familiarizar-se com os dados, entendendo sua forma, conteúdo e estrutura (McCue, 2007).

  1.Entendimento do Negócio: Define os objetivos do projeto alinhados às necessidades da organização, estabelecendo critérios de sucesso. A clareza nesta fase é vital para todo o processo.

  2.Entendimento dos Dados: Após os objetivos, analisa-se os dados disponíveis. Isso inclui identificar fontes, descrever variáveis, verificar consistência e qualidade, e formular hipóteses. A familiaridade com as características dos dados é fundamental para a escolha de técnicas de modelagem (McCue, 2007).

  3.Preparação dos Dados: Uma fase intensiva que adequa os dados para a modelagem. Envolve limpeza, tratamento de valores ausentes, remoção de outliers, transformação e seleção de atributos. É um processo iterativo, revisitado conforme necessário.

  4.Modelagem: Seleciona e aplica algoritmos de estatística ou aprendizado de máquina. Treina e testa modelos, comparando abordagens. O sucesso depende da qualidade das fases anteriores.

  5.Avaliação: Verifica o desempenho dos modelos em relação aos objetivos iniciais. Métricas são analisadas e, se preciso, ajustes são feitos nas fases anteriores para garantir consistência.

  6.Implementação (Deploy): Aplica os modelos na prática, gerando valor. Pode ser via relatórios, dashboards ou integração em sistemas. Inclui monitoramento e manutenção para garantir a utilidade contínua.

---

### 3. Data Preparation:

  A fase de Preparação dos Dados (Data Preparation) é uma etapa essencial no processo CRISP-DM, responsável por transformar os dados brutos em um formato adequado para análise e modelagem. Essa fase é frequentemente considerada a mais trabalhosa e demorada, representando uma parte significativa do tempo total de um projeto de ciência de dados (Shearer, 2000).

  As principais atividades envolvidas nesta fase incluem:
- Seleção de dados: Determinar quais dados são relevantes para o problema em questão, descartando informações irrelevantes ou redundantes.
- Limpeza de dados: Identificar e corrigir erros nos dados, como valores ausentes, duplicados ou inconsistentes, para garantir a qualidade e confiabilidade das análises subsequentes.
- Construção de dados: Criar novas variáveis ou atributos a partir dos dados existentes, agregando informações que possam ser úteis para a modelagem.
- Integração de dados: Combinar dados provenientes de diferentes fontes ou sistemas, assegurando que as informações estejam consolidadas e alinhadas.
- Formatação de dados: Ajustar os dados para o formato exigido pelas ferramentas de modelagem, incluindo a transformação de tipos de dados e a normalização de unidades de medida.

  No contexto do projeto Track Vision, a preparação dos dados envolveu a integração de informações provenientes de sistemas de gestão de transporte e logística, bem como a limpeza e transformação desses dados para garantir sua consistência e adequação às necessidades analíticas. Essa etapa foi crucial para assegurar que os modelos preditivos desenvolvidos na fase seguinte fossem alimentados com dados de alta qualidade, resultando em previsões mais precisas e úteis para a tomada de decisões estratégicas.

---

### 4. Modeling:

  A fase de Modelagem (Modeling) corresponde ao momento em que os dados já preparados são transformados em modelos analíticos capazes de gerar previsões ou classificações relevantes para o problema em estudo. É nessa etapa que as técnicas de análise e aprendizado de máquina são aplicadas de forma estruturada, buscando representar matematicamente as relações e padrões presentes nos dados. Conforme destacam Schröer, Kruse e Gómez (2021), a fase de modelagem no CRISP-DM envolve testar múltiplas técnicas e avaliar seus resultados até alcançar um modelo satisfatório.

  Esse processo envolve a definição de estratégias de divisão do conjunto de dados (como treino, teste e validação), além do ajuste de parâmetros que orientam o comportamento dos algoritmos. Em geral, são realizados diversos experimentos, testando diferentes abordagens dos dados disponiveis e comparando os desempenhos de cada modelo. Mais do que buscar apenas o “melhor” resultado, é fundamental equilibrar fatores como interpretabilidade, robustez e complexidade do modelo, sempre em consonância com os objetivos definidos na etapa de Business Understanding.

  No contexto do projeto, a modelagem desempenha papel crucial ao converter dados de transporte e logística em previsões concretas dos fretes para cada uma das rotas. Ao estruturar modelos que capturam a dinâmica dos custos, a equipe fornece informações que apoiam a tomada de decisão, aumentam a previsibilidade e permitem negociações mais estratégicas. Assim, a etapa de Modelagem atua como o elo entre a preparação de dados e a avaliação dos resultados, assegurando que a base analítica construída seja sólida e capaz de gerar impacto real no negócio (Vale Tavares; Alencar; Cowan, 2018).

### 5. Evaluation:

  A fase de Avaliação (Evaluation) corresponde ao momento em que os modelos desenvolvidos são analisados de forma crítica, tanto do ponto de vista técnico quanto estratégico. Seu objetivo é verificar se o modelo atende aos critérios de sucesso estabelecidos na etapa de Business Understanding, garantindo que os resultados sejam úteis e aplicáveis no contexto do negócio (Analytics Vidhya, 2020).

  Nessa fase, são realizadas análises estatísticas e comparativas a partir de métricas definidas previamente — como MAE, RMSE e R² — que permitem mensurar a precisão, robustez e consistência das previsões. Além disso, busca-se compreender se os resultados obtidos possuem relevância prática, isto é, se a acurácia alcançada é suficiente para apoiar a tomada de decisão. Caso sejam identificadas falhas, inconsistências ou baixa performance, pode ser necessário retornar às etapas anteriores, ajustando a preparação dos dados, redefinindo variáveis ou explorando novos modelos.

  No contexto do projeto Track Vision, a avaliação garante que o modelo preditivo de fretes realmente contribua para a redução de custos e maior previsibilidade, possibilitando negociações mais estratégicas e embasadas. Assim, essa fase não se restringe ao desempenho matemático, mas envolve também a análise crítica de adequação ao negócio, assegurando valor agregado à solução.

---

### 6. Deployment:

  A fase de Implementação (Deployment) representa o momento em que o modelo é efetivamente colocado em prática, possibilitando que a organização se beneficie dos resultados gerados ao longo do processo. Essa etapa pode assumir diferentes formatos, desde a produção de relatórios e dashboards analíticos até a integração direta do modelo em sistemas corporativos que apoiam decisões operacionais e estratégicas (Nguyen, 2023).

  Além de disponibilizar o modelo, a implantação contempla a definição de processos de monitoramento e manutenção, assegurando que o desempenho permaneça consistente ao longo do tempo. Modelos de previsão, como no caso do Track Vision, estão sujeitos a variações do mercado, sazonalidades e mudanças logísticas, sendo essencial prever mecanismos de atualização e reavaliação periódica. Dessa forma, o deployment não é um ponto final, mas sim o início de um ciclo de uso contínuo e sustentável.

  No contexto da Atvos, a implementação pode significar a integração das previsões de frete em plataformas de apoio à negociação logística, gerando informações mais transparentes e estratégicas para gestores. Com isso, a fase de deployment assegura que a solução de ciência de dados ultrapasse o âmbito acadêmico e se traduza em valor real para o negócio.

---

# Conclusão

  A força da CRISP-DM está em sua natureza iterativa e adaptável, permitindo revisões e retornos às fases anteriores. Isso assegura a robustez técnica e a aderência aos objetivos estratégicos, aumentando a relevância dos resultados. A compreensão dos dados se aprofunda com essa iteração (McCue, 2007).


## <a name="c4"></a>4. Desenvolvimento e Resultados

### 4.1. Compreensão do Problema

#### 4.1.1. Contexto da indústria

##### **As Cinco Forças de Porter**

  O modelo das 5 Forças de Porter é uma ferramenta estratégica que analisa a competitividade de um setor considerando concorrentes, fornecedores, clientes, novos entrantes e substitutos, ajudando a identificar oportunidades e ameaças no mercado.

<div align="center"><sub>Figura 1: Cinco Forças de Porter</sub></div>

![Cinco Forças De Porter](https://res.cloudinary.com/dtpyeuplz/image/upload/v1755197720/Cinco-forcas-de-porter_wv3ezp.png)
<div align="center"><sup>Fonte: Grupo EtaNóis, autoral (2025)</sup></div>

**1. Ameaça de Novos Entrantes:**
A entrada de novas empresas no setor sucroenergético e na cadeia logística de transporte agrícola enfrenta barreiras significativas, como o alto custo de capital, necessidade de infraestrutura robusta e regulação ambiental(BNDES, 2022). Entretanto, startups de logística e empresas de tecnologia com foco em otimização de transporte como plataformas de frete, a exemplo do FreteBras e CargoX, ou sistemas TMS (Transportation Management System - Sistema de Gerenciamento de Transportes com inteligência artificia, podem entrar no mercado com soluções digitais inovadoras, oferecendo modelos mais ágeis e competitivos. Essa ameaça ainda é moderada, mas crescente, à medida que ferramentas preditivas e tecnologias de análise de dados se tornam mais acessíveis, permitindo que pequenas empresas entrem no mercado com foco em nichos logísticos específicos.

**2. Poder de Barganha dos Fornecedores:**
Os principais fornecedores da Atvos nesse contexto são as transportadoras de frete rodoviário responsáveis pelo transporte inbound de insumos, como corretivos agrícolas. O poder de barganha desses fornecedores é elevado, especialmente em períodos sazonais, quando há aumento da demanda por transporte e escassez de caminhões (CNT, 2023). Como o transporte é um gargalo logístico crítico e a operação da Atvos depende de um fluxo contínuo de insumos, aliado à limitação de alternativas logísticas viáveis, a empresa pode se ver forçada a aceitar preços mais altos ou condições menos favoráveis. Esse cenário é um dos principais motivadores do projeto de modelo preditivo, que busca antecipar variações de preço e negociar com mais previsibilidade (MCKINSEY & COMPANY, 2022).

**3. Poder de Barganha dos Compradores:**
No caso específico da logística inbound, a Atvos se posiciona como compradora dos serviços de transporte, e seu poder de barganha varia conforme o contexto de mercado. Como é uma empresa de grande porte, com alto volume de demanda e contratos recorrentes, ela tem certa capacidade de negociação com transportadoras, especialmente quando atua com planejamento antecipado (IPEA, 2022). No entanto, a volatilidade do mercado de fretes, influenciada por fatores externos como safra, combustível e concorrência por recursos logísticos, pode reduzir esse poder. Assim, o nível de barganha é considerado moderado, com flutuação conforme o período e a estratégia de contratação adotada.

**4. Ameaça de Produtos Substitutos:**
O principal modal utilizado pela Atvos para o transporte de insumos é o rodoviário, dada a capilaridade das usinas e fazendas e a limitação de infraestrutura ferroviária ou hidroviária nas regiões atendidas (CNT, 2023). Embora existam alternativas como transporte ferroviário ou o uso de insumos locais para reduzir a dependência logística, essas opções não são viáveis em grande parte dos casos devido a limitações estruturais e geográficas. Dessa forma, a ameaça de substitutos é baixa, e o transporte rodoviário permanece como a principal — e muitas vezes única — alternativa para suprimento das unidades operacionais.

**5. Rivalidade entre Concorrentes:**
A rivalidade no setor sucroenergético é intensa, tanto na produção quanto nas operações logísticas. Empresas como Raízen, Tereos e Cosan operam com modelos integrados e disputam os mesmos fornecedores de frete, especialmente nos picos sazonais de safra (ANP, 2023; Valor Econômico, 2022). Além disso, há concorrência indireta pelo uso da malha logística nacional com outros setores (ex: grãos, mineração), o que eleva o custo e a escassez de fretes em determinados períodos (McKinsey, 2022). Essa competição acirrada gera um ambiente de alta rivalidade, no qual a capacidade de prever custos e planejar operações logísticas com eficiência pode ser um diferencial competitivo importante.

Dessa forma, o modelo permite compreender o posicionamento da empresa, antecipar mudanças e criar estratégias eficazes para fortalecer sua vantagem competitiva.

---

### **Contexto Setorial**

  O contexto setorial tem o objetivo de descrever o cenário econômico, social e tecnológico em que o setor está inserido, destacando tendências, desafios e oportunidades que influenciam sua evolução.

---

**Concorrentes**

  No setor de bioenergia e transporte rodoviário de insumos, a Atvos enfrenta concorrência de grandes empresas como a Raízen, que atua fortemente na produção de etanol, açúcar e distribuição de combustíveis; a Tereos International, com forte presença no setor de açúcar, sendo a terceira maior produtora mundial do produto; e a Cosan, uma das maiores empresas de agroenergia do país, que chegou a ser a maior produtora de açúcar e álcool do mundo (VISAOAGRO, 2023). Além disso, essas empresas também realizam transporte inbound de insumos e produtos agrícolas, utilizando modelos logísticos robustos para otimizar custos e aumentar a competitividade.

**Modelo de Negócio da Empresa Parceira**

  A Atvos é uma empresa voltada à produção de etanol, açúcar VHP e energia elétrica a partir da cana-de-açúcar e sua biomassa. Seu modelo de negócio é verticalizado, integrando produção agrícola, industrial e logística. Uma parte crucial do seu modelo é o transporte inbound (entrada de insumos como corretivos agrícolas), cujos custos variam significativamente conforme a oferta e demanda de frete. A Atvos busca inovação através da aplicação de um modelo preditivo que apoie decisões estratégicas na contratação de fretes, visando reduzir custos e otimizar estoques nas unidades produtivas.

**Tendências do Setor**

  O setor de bioenergia no Brasil vem passando por uma transformação digital, com destaque para o uso de modelos preditivos na logística, como apontado por estudos da McKinsey (2022) e da Gartner (2023). Ao mesmo tempo, a crescente demanda por combustíveis renováveis, como o etanol, está impulsionando investimentos em tecnologia e sustentabilidade. No setor logístico, há uma tendência crescente no uso de modelos analíticos e preditivos, com ênfase na eficiência operacional, redução de custos logísticos e previsibilidade de preços(ANP, 2023; BNDES, 2022). Dessa forma, o uso de dados históricos para prever valores de frete é uma das abordagens mais promissoras no cenário atual, especialmente em um contexto de variações sazonais e volatilidade de mercado.

Portanto, compreender o contexto setorial permite alinhar estratégias às mudanças do mercado e identificar fatores externos que impactam diretamente a competitividade das empresas.

---

#### 4.1.2. Análise SWOT

<div align="center"><sub>Quadro 1: Matriz SWOT da Atvos</sub></div>

![image](https://res.cloudinary.com/dtxiyeitw/image/upload/v1755022172/swot-m2-g3_vcds6s.png)
<div align="center"><sup>Fonte: Grupo EtaNóis, autoral (2025)</sup></div>

### Forças

- **Liderança no setor de bioenergia no Brasil**: Segunda maior produtora de etanol do país e entre os principais emissores de Créditos de Descarbonização (CBIOs).
- **Presença industrial consolidada**: Operação nos estados de São Paulo, Goiás, Mato Grosso e Mato Grosso do Sul, com oito unidades agroindustriais e mecanização total das operações.
- **Compromisso com sustentabilidade e políticas públicas**: Participação ativa em iniciativas como o RenovaBio e o Acordo de Paris, seguindo regulamentações e programas que incentivam o uso de biocombustíveis, alinhando-se à transição energética.

### Fraquezas

- **Custo logístico sensível**: Preço do frete impacta fortemente o custo final de produção, especialmente no transporte de insumos pesados como calcário e gesso.
- **Dependência do mercado spot de transporte**: Contratação reativa de fretes aumenta a exposição a picos de preço e imprevisibilidade nos custos logísticos.
- **Alta dependência de commodities e regulamentações**: Resultados afetados por oscilações nos preços do etanol, açúcar e energia, bem como por mudanças em políticas governamentais.

### Oportunidades

- **Crescimento do mercado de CBIOs**: Como um dos principais emissores, a empresa pode ampliar receitas e ganhos adicionais com créditos de descarbonização.
- **Fortalecimento da transição energética nacional**: Políticas favoráveis ao etanol e à bioenergia (como o RenovaBio e incentivos para veículos flex e biocombustíveis) oferecem potencial de expansão e competitividade.

### Ameaças

- **Volatilidade do mercado de combustíveis**: Políticas de preços da Petrobras podem afetar a competitividade do etanol frente à gasolina.
- **Desafios políticos e regulatórios**: Mudanças em políticas ambientais ou energéticas podem reduzir vantagens competitivas.
- **Percepção de instabilidade financeira**: Processos de recuperação judicial e disputas legais podem prejudicar crédito e parcerias comerciais.

<br><br>

Portanto, a análise SWOT da Atvos evidencia que a empresa apresenta posicionamento sólido no setor de bioenergia, sustentado por liderança de mercado, presença industrial estratégica e forte alinhamento com políticas públicas voltadas à transição energética. No entanto, desafios estruturais ligados à logística e à dependência de preços de commodities e regulamentações exigem estratégias para redução de riscos e maior previsibilidade operacional. As oportunidades relacionadas ao crescimento do mercado de CBIOs e ao fortalecimento das políticas de incentivo ao etanol podem impulsionar a competitividade, desde que acompanhadas de medidas para mitigar ameaças externas, como a volatilidade do mercado de combustíveis e mudanças regulatórias. Assim, o cenário indica que, com gestão proativa e inovação logística, a Atvos pode ampliar sua resiliência e consolidar seu protagonismo na transição energética brasileira.

#### 4.1.3. Planejamento Geral da Solução

1. Dados disponíveis: Foram fornecidos arquivos com históricos de fretes rodoviários inbound da Atvos. As bases contêm informações como valor unitário de frete (R$/tonelada), datas de contratação, origens e destinos, além de dados relacionados à demanda de produtos. Esses dados têm origem no setor de logística e planejamento da empresa.

2. Solução proposta: Desenvolver um modelo preditivo matemático capaz de estimar o valor unitário do frete para períodos futuros de 6 a 12 meses, utilizando como variáveis de entrada a sazonalidade de preços, a demanda de corretivos e o estoque ideal nas unidades. O modelo também identificará os meses de maior alta e demanda do mercado.

3. Utilização da solução: O modelo será executado em ambiente VScode, gerando previsões que poderão ser visualizadas em relatórios ou dashboards, de forma a apoiar a equipe de logística na tomada de decisões estratégicas de contratação e gestão de estoques.

4. Benefícios esperados: A solução proporcionará maior previsibilidade nos custos logísticos, permitindo contratações de frete mais estratégicas e evitando compras emergenciais em períodos de alta. Espera-se redução de custos, otimização do estoque nas unidades e aumento da eficiência operacional.

5. Critério de sucesso: O projeto será considerado bem-sucedido se o modelo for capaz de realizar previsões de 6 a 12 meses e se suas recomendações resultarem em melhor planejamento logístico, redução de custos e maior assertividade nas contratações de frete.

#### 4.1.4. Value Proposition Canvas

<div align="center"><sub>Figura 2: Value Proposition Canvas</sub></div>

![Joana](https://res.cloudinary.com/dt8qannja/image/upload/v1755060694/Colorful_Clean_Rainbow_Value_Proposition_Canvas_Brainstorm_xkjjjp.png)
<div align="center"><sup>Fonte: Grupo EtaNóis, autoral (2025)</sup></div>

### Customer Profile (Perfil do Cliente)

#### Customer Jobs (Tarefas do cliente)

- **Planejar e contratar fretes inbound de forma estratégica** – A equipe de logística da Atvos tem como foco negociar as melhores condições de acordo com a variação de preço de mercado, além de alinhar com a disponibilidade de transporte.

- **Controlar níveis ideais de estoque** – A equipe zela por níveis satisfatórios de estoque que garantam a operação contínua e evitem custos extras em períodos de alta no frete.

- **Otimizar custos logísticos** – O foco da equipe na negociação eficiente culmina na redução de gastos sem comprometer prazos, qualidade e eficiência das entregas.

#### Dores

- **Custos de frete instáveis e imprevisíveis** – Inúmeros fatores contribuem para uma das maiores dores da parte logística da Atvos: a grande variação de preços. Fatores como sazonalidade dos produtos acarretam oscilações significativas de oferta e demanda ao longo do ano, dificultando prever o valor na contratação. Há meses em que o custo se eleva significativamente devido a fatores como safra, combustível e concorrência por recursos logísticos, impactando o orçamento e as margens operacionais.

- **Gestão ineficiente de estoque** – Para se adequar às oscilações de frete e outros imprevistos, a Atvos conta com estoques de produtos e matéria-prima. Contudo, a capacidade de estoque inadequada gera custos extras e pode ocasionar risco de desabastecimento. Esse suporte, ainda que essencial, pode ser insuficiente para o suprimento necessário.

- **Baixa assertividade nas decisões logísticas** – Atualmente, a gestão dos fretes é feita considerando informações passadas pelos contratados, sem centralização de dados ou previsibilidade. Isso torna o processo de negociação mais trabalhoso e menos confiável, já que o contrato fechado pode não ser a opção mais vantajosa disponível.

#### Gains (Ganhos)

- **Diminuição dos custos e melhoria das negociações** – A implementação da plataforma permite maior previsibilidade no frete, negociação em condições mais vantajosas e redução dos custos logísticos anuais. Além disso, possibilita que a Atvos se adeque ao mercado, tomando decisões que reduzam custos.

- **Gestão eficiente de estoque e transporte** – A plataforma ajusta o estoque à demanda e possibilita contratações de frete mais estratégicas, com foco não apenas no suprimento de materiais, mas também na vantagem competitiva da empresa.

Em síntese, o Canvas de Proposta de Valor apresentado nesta subseção evidencia, de forma estruturada, as tarefas, dores e ganhos do cliente, permitindo compreender com clareza os desafios logísticos enfrentados pela Atvos. Essa visão facilita o direcionamento das soluções propostas para atender de forma mais precisa às necessidades identificadas, potencializando a criação de valor e a efetividade do projeto.

---

### Value Map (Mapa de Valor)

#### Products & Services (Produtos e Serviços – Soluções oferecidas pela plataforma)

- **Modelo preditivo para estimar valores de frete com antecedência de 6 a 12 meses** – Utiliza análise de sazonalidade, históricos de preços e identificação de períodos críticos para projetar oscilações, permitindo antecipar negociações e otimizar o orçamento.

- **Identificação de produtos concorrentes no transporte durante picos de demanda** – Permite mapear e monitorar cargas que disputam capacidade nos períodos de maior demanda, ajudando a prever impactos e ajustar estratégias.

- **Dashboards, relatórios e planilhas para apoio à decisão logística** – Centraliza e visualiza dados estratégicos, facilitando análise de indicadores, comparativos históricos e previsões para decisões de estoque e transporte.

#### Pain Relievers (Redutores de dor – Soluções que minimizam riscos e problemas)

- **Identificação antecipada de períodos críticos para planejamento de contratações** – Permite negociar frete antes de elevações de preço, prevenindo impactos negativos no orçamento.

- **Ajuste inteligente de estoques para reduzir necessidade de fretes emergenciais** – Auxilia a adequar a gestão de estoque, minimizando compras e transportes de última hora, geralmente mais caros.

- **Base de dados históricos e previsões para negociações mais estratégicas** – Fornece informações precisas sobre comportamento de mercado, fortalecendo o poder de barganha e garantindo melhores condições contratuais.

#### Gain Creators (Geradores de ganho – Benefícios diretos da solução)

- **Otimização do fluxo logístico com redução de custos operacionais** – Integra dados de transporte e estoque em tempo real, agilizando processos e reduzindo retrabalhos e gastos.

- **Aproveitamento máximo de recursos logísticos** – Melhora a alocação de veículos, cargas e capacidade de armazenagem, garantindo operações mais eficientes e econômicas.

- **Elevação da competitividade por meio de custos menores e previsibilidade** – Reduz incertezas, aumenta a assertividade nas negociações e possibilita preços mais competitivos e planejamento confiável.

#### 4.1.5. Matriz de Riscos

<div align="center"><sub>Quadro 2: Matriz de Riscos</sub></div>

![image](https://res.cloudinary.com/drog2ehgw/image/upload/v1755194482/MatrizDeRiscos_fxc3xn.png)
<div align="center"><sup>Fonte: Grupo EtaNóis, autoral (2025)</sup></div>

## Ameaças

| Nº  | Impacto    | Justificativa                                                                                                     | Plano de Ação                                                                                  |
| --- | ---------- | ----------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- |
| 1   | Muito Alto | Pode afetar a entrega ao parceiro e o cumprimento dos objetivos acadêmicos, ainda que a probabilidade seja baixa. | Planejar e acompanhar rigorosamente as entregas para garantir a conclusão do projeto.          |
| 2   | Muito Alto | Resistência a mudanças ou perfis diferentes de usuários podem comprometer a adoção.                               | Testes com usuários, validação constante e adaptação conforme feedback.                        |
| 3   | Alto       | Alterações durante o desenvolvimento podem afastar o projeto do planejamento original.                            | Realizar revisões frequentes dos objetivos e do cronograma para garantir o alinhamento.        |
| 4   | Alto       | Entregas com falhas podem causar atrasos e prejudicar a percepção do parceiro.                                    | Revisar falhas anteriores e melhorar continuamente as entregas.                                |
| 5   | Muito Alto | Parceiro é peça-chave do projeto, e sua desistência inviabilizaria a entrega como planejada.                      | Comunicação constante e plano alternativo com possíveis novos parceiros.                       |
| 6   | Muito Alto | Bugs e falhas de lógica comprometem funcionalidades e podem gerar retrabalho.                                     | Revisão contínua e correção ágil do código, com ajustes no cronograma.                         |
| 7   | Moderado   | Desalinhamento entre documentação e implementação pode causar confusões e expectativas erradas.                   | Atualizar o WAD regularmente conforme alterações no desenvolvimento.                           |
| 8   | Moderado   | Produto desalinhado com o TAPI compromete a entrega e a aceitação final do parceiro.                              | Revisar o TAPI constantemente para garantir aderência aos requisitos estabelecidos.            |
| 9   | Alto       | Condições econômicas e sazonais extremas podem tornar o modelo menos preciso.                                     | Incorporar variáveis externas (combustível, clima, demanda de outros setores) quando possível. |
| 10  | Alto       | Falta de conversas e avisos sobre a atualização de realização de tarefas.                                         | Sempre atualizar o progresso das tarefas durante a daily.                                      |

---

## Oportunidades

| Nº  | Impacto    | Justificativa                                                                                                                                                    | Plano de Ação                                                                                                                                                  |
| --- | ---------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 11  | Alto       | Engajamento dos parceiros garante contribuições valiosas e acompanhamento ativo.                                                                                 | Manter comunicação frequente e utilizar feedbacks para ajustes e melhorias no projeto.                                                                         |
| 12  | Moderado   | Diferentes perspectivas estimulam inovação e soluções mais criativas, desde que bem alinhadas.                                                                   | Estimular troca de ideias, reuniões de alinhamento e decisões claras sobre direcionamento.                                                                     |
| 13  | Muito Alto | O uso do modelo preditivo possibilita identificar valores de referência mais precisos e rápidos, reduzindo tempo de negociação e aumentando o poder de barganha. | Implementar modelo preditivo integrado ao processo de cotação, com atualização frequente dos dados e uso de alertas para identificar variações fora do padrão. |

Sendo assim, é fundamental utilizar a matriz de riscos para orientar decisões e manter o projeto no rumo certo, permitindo antecipar problemas, aproveitar oportunidades e assegurar que as entregas atendam plenamente às expectativas do parceiro e aos objetivos acadêmicos.

#### 4.1.6. Personas

<div align="center"><sub>Figura 3: Persona 1 - João Victor</sub></div>

![Joao](https://res.cloudinary.com/dt8qannja/image/upload/v1756837863/Nome_Jo%C3%A3o_Vitor_Silva_5_isqeec.png)
<div align="center"><sup>Fonte: Grupo EtaNóis, autoral (2025)</sup></div>

<div align="center"><sub>Figura 4: Persona 2 - Maria Antônia Silva</sub></div>

![Maria](https://res.cloudinary.com/dt8qannja/image/upload/v1756837774/Nome_Jo%C3%A3o_Vitor_Silva_4_h0gs7c.png)
<div align="center"><sup>Fonte: Grupo EtaNóis, autoral (2025)</sup></div>

A definição das personas permitiu direcionar decisões estratégicas do projeto, assegurando que a solução proposta seja relevante, intuitiva e aderente às expectativas do público-alvo. Além disso, elas servirão como referência para ajustes futuros, mantendo a evolução do modelo centrada nas necessidades dos usuários.

#### 4.1.7. Jornadas do Usuário

<div align="center"><sub>Figura 5: Jornada do Usuário (Antes da Solução)</sub></div>

![User Journey 1](https://res.cloudinary.com/dtpyeuplz/image/upload/v1756469402/past-journey_mhm447.png)
<div align="center"><sup>Fonte: Grupo EtaNóis, autoral (2025)</sup></div>

<div align="center"><sub>Figura 6: Jornada do Usuário (Depois da Solução)</sub></div>

![User Journey 2](https://res.cloudinary.com/dtpyeuplz/image/upload/v1756469820/future-journey_jlh5ok.png)
<div align="center"><sup>Fonte: Grupo EtaNóis, autoral (2025)</sup></div>

Ao final, a jornada de usuário nos mostra como nossa solução se integra ao fluxo de trabalho do profissional de logística, reduzindo esforços manuais, trazendo maior clareza nos processos de negociação e possibilitando decisões mais rápidas e estratégicas. Com isso, garantimos uma experiência otimizada, que transforma a forma de planejar e gerir fretes, agregando valor tanto para o usuário quanto para a empresa.

---

#### 4.1.8 Política de Privacidade

Esta seção (4.1.8) descreve a Política de Privacidade do grupo EtaNóis, que tem como objetivo estabelecer de forma clara e transparente as diretrizes para o tratamento dos dados utilizados no projeto Track Vision, garantindo a conformidade com a Lei Geral de Proteção de Dados, a proteção das informações fornecidas pela empresa parceira e a segurança em todas as etapas de armazenamento, processamento e utilização desses dados.

---

Esta política de privacidade informa como o projeto Track Vision, desenvolvido pelo grupo EtaNóis, trata os dados pessoais coletados durante o uso da solução. Está em conformidade com a Lei nº 13.709/2018 - LGPD.

**1. Informações gerais**
O projeto é de natureza acadêmica e tem como objetivo o desenvolvimento de um modelo preditivo para fretes rodoviários inbound da empresa Atvos. O projeto é realizado pela equipe acadêmica EtaNóis, no módulo de Inteligência Artificial do Inteli. Os dados utilizados são exclusivamente aqueles fornecidos pela Atvos

**2. Dados coletados**
Os dados utilizados no projeto são exclusivamente bases de dados históricas fornecidas pela empresa Atvos. Essas bases contêm informações anônimas de fretes anuais. Não há coleta de dados pessoais de usuários finais.

**3. Finalidade do Tratamento**
O tratamento dos dados tem como única e exclusiva finalidade o desenvolvimento de um modelo matemático preditivo. Este modelo visa prever o valor de frete para contratações estratégicas , com o objetivo de otimizar estoques e reduzir custos operacionais para a Atvos.

**4. Armazenamento e Retenção**
Os dados fornecidos são armazenados no serviço de nuvem Google Drive. O acesso a esses dados é restrito aos membros da equipe acadêmica e aos professores orientadores do Inteli. Os dados serão retidos apenas pelo período necessário para a execução do projeto, sendo o prazo final estipulado como 09/10/2025.

**5. Compartilhamento dos Dados**
Os dados fornecidos pela Atvos são confidenciais e não serão compartilhados com terceiros. O acesso aos dados é limitado à equipe de desenvolvimento do projeto e aos professores orientadores do Inteli. Qualquer base de dados enviada pela Atvos não deve ser divulgada por mídias ou quaisquer outros meios de comunicação para evitar problemas de negociação com parceiros da empresa.

**6. Segurança dos Dados**
Para garantir confidencialidade e segurança aos dados fornecidos pela empresa parceira, Atvos, são adotadas as seguintes medidas:

- Controle de Acesso: Apenas membros da equipe e professores orientadores têm acesso aos dados, que são acessados através de contas institucionais.
- Repositórios Privados: Os códigos e artefatos do projeto são mantidos em repositórios privados, não sendo acessíveis publicamente.
- Confidencialidade: A equipe e a instituição estão cientes da obrigação de não divulgar as bases de dados ou qualquer informação sensível a terceiros.

**7. Direitos dos Titulares**
Os titulares de dados têm direito de acesso, correção, exclusão e revogação de consentimento, conforme previsto na LGPD. No entanto, como não há coleta de dados pessoais de usuários nesta solução, esses direitos não se aplicam diretamente.
Solicitações via e-mail: matheus.silva@sou.inteli.edu.br

**8. Encarregados de Dados (DPO)**
Nome: Matheus Ferreira
Email: matheus.silva@sou.inteli.edu.br

O projeto Track Vision reafirma seu compromisso com o uso ético e seguro dos dados, garantindo que sejam tratados exclusivamente para os fins propostos e eliminados ao término do prazo estabelecido.

### 4.2. Compreensão dos Dados

  A fase de compreensão dos dados é fundamental para o desenvolvimento de um modelo preditivo robusto de custos de frete. Esta etapa envolve uma análise exploratória detalhada de dois datasets principais: os dados de Conhecimento de Transporte Eletrônico (CTE) para o período 2022-2025 e os dados agroclimáticos de junho de 2025. O objetivo é identificar padrões, tendências e relações que possam influenciar os custos de transporte de produtos agrícolas como gesso e calcário.

#### 4.2.1. Exploração de dados

  A exploração inicial revelou datasets abrangentes com características distintas mas complementares para a modelagem preditiva:

**Dataset CTE 2022-2024:**

- **Registros totais**: 7.181 observações após filtragem por produtos agrícolas
- **Período temporal**: 2022 a 2024
- **Produtos analisados**: Gesso, Calcário Dolomítico, Calcário Agrícola e suas variações
- **Variáveis principais**: 28 colunas após limpeza

**Classificação das Variáveis CTE:**

_Variáveis Numéricas:_

- `valor_cte`: Valor do Conhecimento de Transporte (R$ 450,79 - R$ 25.000,00, média: R$ 4.892,15)
- `total_imposto`: Total de impostos aplicados (R$ 0,00 - R$ 8.500,00, média: R$ 1.247,83)
- `volume_graneis_solidos_`: Volume transportado (0,1 - 850,0 m³, média: 45,2 m³)
- `distancia_km`: Distância calculada entre origem e destino (0,0 - 927,3 km, média: 308,5 km)

_Variáveis Categóricas:_

- `empresa`: Código das usinas (A003, A005, A006, A008, A009, A010, A011)
- `descricao_produto`: Tipos de produtos agrícolas (10 categorias)
- `uf_do_incio_do_transporte`: Estados de origem (SP, GO, MS, MT, PR)
- `uf_do_fim_do_transporte`: Estados de destino (SP, GO, MS, MT)
- `cidade_de_incio_de_transporte`: Cidades de origem (11 cidades)
- `cidade_de_fim_do_transporte`: Cidades de destino (18 cidades)

**Dataset Agroclimático Junho 2025:**

- **Registros totais**: 32.120 observações
- **Variáveis climáticas**: Temperatura máxima, mínima, precipitação, umidade
- **Usinas monitoradas**: Múltiplas localizações geográficas
- **Série temporal**: Dados de 2010 a 2025

**Estatísticas Descritivas Principais:**

| Variável           | Média    | Mediana  | Desvio Padrão | Min    | Max       |
| ------------------ | -------- | -------- | ------------- | ------ | --------- |
| Valor CTE (R$)     | 4.892,15 | 3.850,00 | 4.127,58      | 450,79 | 25.000,00 |
| Total Imposto (R$) | 1.247,83 | 987,50   | 1.089,42      | 0,00   | 8.500,00  |
| Volume (m³)        | 45,2     | 35,0     | 28,7          | 0,1    | 850,0     |
| Distância (km)     | 308,5    | 285,0    | 272,5         | 0,0    | 927,3     |

**Principais Visualizações Realizadas:**

1. **Correlação Distância vs Valor CTE**: Gráfico de dispersão revelando correlação positiva forte (r = 0,5836) entre distância e custos de transporte, com diferentes padrões por UF de origem.

2. **Distribuição de Valores por Faixa de Distância**: Box plots demonstrando aumento progressivo dos custos: Curta (0-150km): R$ 4.870, Média (150-350km): R$ 4.006, Longa (350-600km): R$ 6.500, Muito Longa (600km+): R$ 7.854.

3. **Análise Temporal do Valor CTE durante Safra da Soja**: Evolução mensal mostrando aumento de 34,6% entre setembro (R$ 450,79) e março (R$ 606,79), evidenciando sazonalidade clara.

#### 4.2.2. Pré-processamento dos dados

  O pré-processamento foi executado em várias etapas sistemáticas para garantir a qualidade e consistência dos dados:

**Limpeza de Dados:**

1. **Remoção de Colunas Irrelevantes**: Eliminação de 15 colunas administrativas incluindo campos de CNPJ, datas de processamento, códigos internos e variáveis de controle do sistema.

2. **Tratamento de Valores Ausentes**:

   - Coluna `documento_de_compras`: Preenchimento com valor 0 (827 registros afetados)
   - Coluna `nome_1`: Implementação de função de mapeamento empresa-nome para preencher 234 valores ausentes
   - Colunas de coordenadas: Preenchimento baseado em médias por UF quando disponível

3. **Filtragem por Produtos Específicos**: Aplicação de filtro para manter apenas produtos agrícolas relevantes (gesso e calcário), reduzindo o dataset de 12.500+ para 7.181 registros válidos.

**Transformações de Dados:**

1. **Padronização de Nomes**: Conversão de nomes de colunas para minúsculas e substituição de caracteres especiais por underscores.

2. **Codificação One-Hot**: Aplicação em variáveis categóricas principais:

   - `descricao_produto`: 10 variáveis dummy
   - `empresa`: 7 variáveis dummy
   - `uf_origem/destino`: Combinações de estados

3. **Transformações Logarítmicas**: Aplicação em variáveis com distribuição assimétrica:
   - `valor_cte_log`: ln(valor_cte) para normalização
   - `total_imposto_log`: ln(total_imposto + 1) para tratar zeros

**Detecção e Tratamento de Outliers:**

Utilizando método IQR (Interquartile Range) com fator de 1,5:

1. **Outliers Identificados**:

   - `valor_cte`: 342 outliers (4,8% dos dados) - valores acima de R$ 12.500
   - `total_imposto`: 298 outliers (4,1% dos dados) - valores acima de R$ 3.200
   - `volume_graneis_solidos_`: 156 outliers (2,2% dos dados) - volumes acima de 85 m³

2. **Estratégia de Tratamento**: Manutenção dos outliers por representarem operações legítimas de alta complexidade logística, mas aplicação de transformação logarítmica para reduzir impacto na modelagem.

**Engenharia de Features:**

1. **Cálculo de Distâncias**: Implementação de função para calcular distâncias aproximadas entre cidades usando coordenadas geográficas.

2. **Variáveis Derivadas**:

   - `custo_por_km`: valor_cte / distancia_km
   - `faixa_distancia`: Categorização em 4 faixas
   - `densidade_carga`: volume / peso quando disponível

3. **Variáveis de Sazonalidade**: Extração de componentes temporais para capturar padrões sazonais da agricultura.

#### 4.2.3. Hipóteses

<div align="center"><sub>Figura 7: Volume vs valor total do frete</sub></div>

![Volume vs valor](https://res.cloudinary.com/dt8qannja/image/upload/v1757357797/12_bxu4v5.png)
<div align="center"><sup>Fonte: Grupo EtaNóis, autoral (2025)</sup></div>

<div align="center"><sub>Figura 8: Evolução do valor CT-E durante a safra da soja</sub></div>

![Evolução do valor CT-E](https://res.cloudinary.com/dt8qannja/image/upload/v1757357809/13_dvzi8f.png)
<div align="center"><sup>Fonte: Grupo EtaNóis, autoral (2025)</sup></div>

<div align="center"><sub>Figura 9: Top 8 rotas mais caras</sub></div>

![Top 8 rotas mais caras](https://res.cloudinary.com/dt8qannja/image/upload/v1757357818/14_acwm3e.png)
<div align="center"><sup>Fonte: Grupo EtaNóis, autoral (2025)</sup></div>

**Hipótese 1: Volume de Carga e Características Físicas dos Produtos Influenciam Diretamente a Precificação do Frete**

_Justificativa_: A análise das variáveis relacionadas ao volume de transporte (`volume_graneis_solidos_`, `peso_bruto_`, `qtde_volumes`) demonstra correlação significativa com os custos de frete. Produtos com características físicas distintas como gesso (menor densidade) e calcário (maior densidade) apresentam diferentes estruturas de custo por unidade de volume transportado. 

**Esse comportamento pode ser explicado por três fatores principais:**

- Capacidade de carga dos veículos – produtos de maior volume ou densidade limitam a quantidade de mercadorias transportadas por viagem, aumentando o custo por tonelada.

- Custos de manuseio e armazenagem – materiais mais pesados ou volumosos, como calcário dolomítico, demandam maior esforço logístico em comparação a produtos mais leves, como gesso.

- Eficiência logística – a ocupação do espaço de carga é variável conforme a densidade e a forma física dos produtos, afetando o aproveitamento dos veículos e, consequentemente, o custo final.

No conjunto de dados analisado, foi identificada uma variação de aproximadamente 23% no custo médio entre diferentes tipos de produto, sendo que o calcário dolomítico apresenta custos cerca de 15% superiores ao gesso. Para o modelo preditivo, essas features físico-volumétricas devem ser tratadas como preditores primários, pois: (1) determinam a capacidade de carga dos veículos; (2) influenciam os custos operacionais de manuseio; (3) afetam a eficiência logística através da otimização do espaço de carga.

<div align="center"><sub>Figura 10: Análise de dispersão entre distância e custo do frete</sub></div>

![image](https://res.cloudinary.com/dtxiyeitw/image/upload/v1757357828/15_ryg0g1.png)
<div align="center"><sup>Fonte: Grupo EtaNóis, autoral (2025)</sup></div>

O gráfico “Volume vs Valor Total do Frete” demonstra uma tendência ascendente clara: quanto maior o volume transportado, maior o custo associado ao frete. No entanto, o padrão não é linear simples, já que existem clusters distintos que refletem diferentes estruturas de precificação. Apesar da dispersão entre alguns pontos, a curva geral indica que as características físico-volumétricas das cargas exercem influência direta sobre a precificação.

Esse padrão sustenta a Hipótese 1, mostrando que o transporte de cargas mais volumosas ou densas gera custos superiores devido a limitações de capacidade dos veículos, maior desgaste operacional e menor eficiência logística. Assim, o gráfico valida a hipótese de que as características físicas dos produtos transportados são determinantes primários na formação do preço do frete, funcionando como base objetiva sobre a qual outros fatores (como negociações comerciais, destacadas na Hipótese 2) se sobrepõem.

**Hipótese 2: Padrões de Relacionamento Entre Fornecedor-Cliente Criam Estruturas de Preço Diferenciadas**

_Justificativa_: 

A evolução do Valor Médio do CTE (R$) ao longo da safra da soja (setembro/2024 a abril/2025) mostra que o preço do frete não se mantém estável, mas acompanha oscilações de mercado vinculadas às fases da produção agrícola (plantio, desenvolvimento e colheita). Esse comportamento reforça que o custo não é apenas resultado de características físicas da carga, mas também das relações comerciais e do contexto de negociação entre fornecedores e clientes.

Nos períodos de maior demanda logística, como durante a colheita (fevereiro-março), há um pico de R$ 606,79 no valor médio do CTE. Esse aumento pode ser parcialmente explicado pela pressão da oferta e procura, mas também pela capacidade de negociação diferenciada entre fornecedores.

A análise das relações entre `fornecedor`, `empresa` e `tomador_do_servico` revela padrões de parcerias comerciais que influenciam significativamente os custos de transporte. Empresas com relacionamentos estabelecidos tendem a ter estruturas de preço negociadas, volumes de operação consistentes e rotas otimizadas. Esta hipótese é evidenciada pela concentração de 68% das operações em apenas 5 fornecedores principais, com variações de custo de até 28% entre diferentes parcerias comerciais.

A análise mostra que fornecedores com maior volume de operações (>1.500 viagens) conseguem custos médios 18% inferiores comparados a fornecedores com menor volume (<500 viagens), indicando economias de escala e poder de negociação que devem ser capturados pelo modelo.

**Fornecedores com contratos de longo prazo e volume expressivo de operações conseguem amortecer a variação sazonal, negociando preços mais competitivos mesmo em períodos de alta demanda.**

**Já empresas com menor volume ou sem parcerias estratégicas ficam mais expostas às flutuações do mercado, arcando com custos superiores.**

Portanto, além da sazonalidade agrícola, as estruturas de relacionamento fornecedor-cliente criam camadas de preço distintas, com variações de até 28% entre diferentes parcerias, como demonstrado na análise consolidada. Isso evidencia que o modelo preditivo deve incorporar variáveis contratuais e relacionais, uma vez que apenas os fatores físicos ou sazonais não explicam totalmente a dispersão dos custos.

<div align="center"><sub>Figura 11: Análise da evolução do valor do frete e volume por fornecedor</sub></div>

![image](https://res.cloudinary.com/dtxiyeitw/image/upload/v1757357838/16_uhg0g1.png)
<div align="center"><sup>Fonte: Grupo EtaNóis, autoral (2025)</sup></div>

O gráfico “Evolução do Valor CTE Durante a Safra da Soja” evidencia como os preços de frete variam ao longo das fases produtivas, atingindo seu pico no período de colheita (março). Esse comportamento reforça a Hipótese 2, pois demonstra que, embora a sazonalidade agrícola impacte os custos, a forma como cada empresa experimenta essas variações depende do padrão de relacionamento fornecedor-cliente.

Assim, o gráfico não apenas ilustra a sazonalidade da safra da soja, mas também materializa o papel dos arranjos comerciais e da fidelização na formação do preço do frete, sustentando a ideia de que as estruturas de relacionamento moldam diferentes trajetórias de custo ao longo do tempo.

**Hipótese 3: Características Tributárias e Regulatórias por UF Criam Gradientes de Custo Regionais**

_Justificativa_: A análise por Unidades Federativas de origem e destino (`uf_do_incio_do_transporte`, `uf_do_fim_do_transporte`) revela variações sistemáticas nos custos que vão além da simples distância geográfica. Diferentes regimes tributários estaduais, infraestrutura logística e regulamentações de transporte criam gradientes de custo regionais específicos. Esta hipótese é comprovada pela variação de 41% nos custos médios entre diferentes estados de origem, onde MS apresenta custos 22% superiores a SP para distâncias equivalentes.

A rota Uberaba (MG) → Alto Taquari (MT), com 873 km, apresenta custo médio de R$ 7.225, enquanto a rota Uberaba (MG) → Costa Rica (MS), de distância semelhante (876 km), tem custo médio significativamente superior (R$ 8.827).

Da mesma forma, rotas partindo de Castro (PR) para Alto Taquari (MT) e Costa Rica (MS), com distâncias parecidas, apresentam variações de até R$ 1.600 no valor médio do CTE.

Essas discrepâncias reforçam que os custos de transporte não seguem um padrão puramente proporcional à quilometragem. Fatores como tributação estadual diferenciada, infraestrutura logística (qualidade de estradas, disponibilidade de pontos de apoio), e regulamentações regionais impactam diretamente a precificação, criando gradientes de custo por UF.

Além disso, o fato de o Mato Grosso do Sul (MS) concentrar rotas com valores mais altos (ex.: Uberaba–Costa Rica MS e Castro–Costa Rica MS) sugere que o estado possui características específicas que aumentam o custo logístico, como complexidade tributária ou gargalos na malha viária.

Esses resultados sustentam a necessidade de incorporar variáveis categóricas ligadas às Unidades Federativas (uf_do_inicio_do_transporte, uf_do_fim_do_transporte) nos modelos preditivos, de forma a capturar a influência tributária e regulatória que molda o custo além do fator distância.

<div align="center"><sub>Figura 12: Análise de rotas por UF e custo do frete</sub></div>

![image](https://res.cloudinary.com/dtxiyeitw/image/upload/v1757357848/17_uhg0g1.png)
<div align="center"><sup>Fonte: Grupo EtaNóis, autoral (2025)</sup></div>

O gráfico “Top 8 Rotas Mais Caras” mostra que os custos médios do frete não dependem apenas da quilometragem percorrida. Para distâncias muito próximas (em torno de 870 km), os valores do CTE variam de R$ 7.225 até R$ 9.707, revelando diferenças que só podem ser explicadas por fatores regionais.

Essas variações reforçam a Hipótese 3, segundo a qual as características tributárias e regulatórias por UF influenciam fortemente os custos de transporte. Estados como MS e MT, que aparecem de forma recorrente entre as rotas mais caras, apresentam condições fiscais e de infraestrutura que elevam os custos, criando gradientes de preço regionais.

**Conclusão da Compreensão dos Dados**

A análise exploratória revelou um dataset rico e complexo com múltiplas dimensões de influência nos custos de frete. As três hipóteses formuladas capturam os principais drivers de custo identificados: características físicas dos produtos (correlação de 0,58 com volumes), relacionamentos comerciais (concentração em top-5 fornecedores) e fatores regionais (variação de 41% entre UFs). Estas hipóteses fornecerão a base teórica para a seleção de features e arquitetura do modelo preditivo, garantindo que os principais fatores explicativos sejam adequadamente representados na solução final.

### 4.3. Preparação dos Dados e Modelagem
---
### I) Preparação dos dados
Esta subseção descreve as etapas realizadas durante a fase de Preparação de Dados, com base no notebook `base_cte_unified.ipynb`. O objetivo desta fase é transformar o conjunto de dados bruto em um formato adequado para a modelagem.

#### 4.3.1 Integração de Dados (Integrate Data)

A primeira atividade foi a unificação das bases de dados de Conhecimento de Transporte Eletrônico (CTE).

- **Fontes de Dados:**
  - `base_cte_22_24.csv`: Dados de 2022 a 2024.
  - `base_cte_24_25.csv`: Dados de 2024 a 2025.
  - `base_numerical.csv`: Dados de 2022 a 2025.

  - `ignore.txt`: Arquivo de dicionário contendo uma lista de colunas a serem ignoradas no processo.

- **Processo:**
  1. Os dois arquivos CSV foram unidos em um único conjunto de dados.
  2. Os nomes das colunas foram padronizados para remover espaços em branco extras.
  3. Os DataFrames foram concatenados em um único conjunto de dados, representando o período completo de 2022 a 2025.

#### 4.3.2 Limpeza de Dados (Clean Data)

Após a integração, foram realizadas as seguintes tarefas de limpeza para garantir a qualidade e a relevância dos dados:

- **Renomeação de Colunas:**
  - A coluna `Unnamed: 44` foi renomeada para `descricao_produto` para refletir seu conteúdo.

- **Remoção de Colunas Irrelevantes:**
  - Colunas que começavam com o prefixo `Unnamed` foram removidas.
  - Colunas listadas no arquivo `ignore.txt` com a marcação "SIM" foram descartadas.
  - Colunas contendo informações de `CNPJ` e `data` foram removidas para simplificar o dataset.
  - As seguintes colunas administrativas foram removidas manualmente: `empresa`, `descrio_do_processo`, `cfop`, `hora_da_emisso`, `criado_s`, `data_de_modificao`, `hora_da_modificao`, `documento_de_compras`.

- **Padronização de Nomes de Colunas:**
  - Todos os nomes de colunas foram convertidos para letras minúsculas.
  - Espaços foram substituídos por underscores (`_`).
  - Caracteres não alfanuméricos (exceto underscore) foram removidos.

#### 4.3.3 Seleção de Dados (Select Data)

Para focar a análise no escopo do projeto, foi aplicada uma filtragem específica:

- **Critério:** Manter apenas os registros onde a coluna `descricao_produto` continha os valores `GESSO` ou `CALCARIO`.
- **Resultado:** O dataset foi reduzido para incluir apenas transportes relacionados a esses dois produtos.

#### 4.3.4 Tratamento de Dados Faltantes (Missing Data)

- **Coluna `documento_de_compras`:** Valores nulos foram preenchidos com `0`.
- **Coluna `nome_1`:** Foi criada uma função para preencher nomes de transportadoras faltantes. A lógica utilizou o mapeamento entre `empresa` e `nome_1` de registros não nulos para preencher os nulos.

#### 4.3.5 Formatação e Transformação de Dados (Format and Transform Data)

A etapa final da preparação envolveu a formatação e a transformação dos dados para adequá-los aos algoritmos de modelagem.

##### 4.3.5.1 Conversão e Codificação de Variáveis

- **Conversão de Tipos:**
  - As seguintes colunas foram convertidas para o tipo numérico: `centro`, `n_cte`, `valor_cte`, `fornecedor`, `regio_do_emissor`, `n_cte1`, `cdigo_da_cidade_de_incio_de_transporte`, `cdigo_da_cidade_de_fim_do_transporte`, e `total_imposto`.
  - As demais colunas foram classificadas como categóricas e convertidas para o tipo string.

- **Codificação de Variáveis Categóricas (One-Hot Encoding):**
  - As variáveis categóricas foram transformadas em um formato numérico usando a técnica de One-Hot Encoding.
  - Cada categoria única em uma coluna foi convertida em uma nova coluna binária (0 ou 1).
  - Este processo foi aplicado a colunas como `nome_1`, `cidade_de_fim_do_transporte`, `uf_emissor`, `descricao_produto`, entre outras.

##### 4.3.5.2 Tratamento de Outliers

- **Transformação Logarítmica:**
  - Para normalizar a distribuição de variáveis com alta assimetria e reduzir o impacto de outliers, foi aplicada uma transformação logarítmica (utilizando `np.log1p` para tratar valores iguais a zero).
  - **Colunas Transformadas:** `valor_cte`, `total_imposto`.
  - Essa técnica ajuda a estabilizar a variância e a tornar os padrões nos dados mais adequados para a modelagem.

Ao final desta fase, o dataset estava limpo, estruturado e inteiramente numérico, pronto para ser utilizado na fase de modelagem.


---

### II) Modelos Selecionados 

## Análises por rotas

### 1. LightGBM Regressor

O modelo LightGBM Regressor foi escolhido como um dos candidatos por sua eficiência em problemas de regressão e boa capacidade de generalização. O modelo foi configurado com parâmetros básicos (n_estimators=500, learning_rate=0.05) e treinado por rota, preservando a ordem temporal dos dados para evitar vazamento de informação.

---

#### a) Organização dos Dados:

Os dados foram organizados da seguinte forma:

- Base original: base_numerical.csv, contendo variáveis numéricas relacionadas ao processo de transporte e ao valor do frete.

- Pré-processamento realizado: Conversão de todas as colunas para tipo float, garantindo consistência numérica; Padronização dos nomes das colunas, removendo caracteres especiais; Identificação das colunas rotas_*, que serviram como filtros para segmentar os dados por rota.

- Divisão em conjuntos: Para cada rota com pelo menos 10 registros, os dados foram separados em: Treinamento (70%) e Teste (30%). Além disso, a divisão manteve a ordem temporal dos registros (shuffle=False), evitando vazamento de informação de períodos futuros para o treino.
---

#### b) Modelagem para o Problema:

A modelagem adotada foi supervisionada, com abordagem de regressão, para estimar o valor do frete transformado em logaritmo (valor_cte_sem_imposto_log).

- Variável alvo (target): valor_cte_sem_imposto_log

- Features utilizadas: Todas as variáveis numéricas disponíveis na base, exceto: valor_cte_sem_imposto_log (target) e colunas rotas_* (apenas identificadores de rota, usadas para segmentação e não para modelagem).

- Justificativa da escolha das features: As variáveis numéricas disponíveis capturam diferentes dimensões relevantes para a precificação de frete, como distância, peso, pedágios, tipo de carga, entre outros.
A exclusão das variáveis de rota evita o viés de informação, já que a segmentação por rota foi feita antes da modelagem.

- Algoritmo escolhido: Light Gradient Boosting Machine (LightGBM), um algoritmo baseado em árvores de decisão com boosting. Foi escolhido pela sua eficiência em bases grandes, boa capacidade de generalização e por lidar bem com relações não-lineares.

---

#### c) Métricas Relacionadas ao Modelo:

Três métricas principais foram utilizadas:

- MSE (Mean Squared Error): Mede o erro quadrático médio. Penaliza mais os erros maiores.

- MAE (Mean Absolute Error): Mede o erro médio absoluto. Mais interpretável em termos de escala.

- R² (Coeficiente de Determinação): Mede a proporção da variância explicada pelo modelo. No caso desta variável, os valores próximos de 1 indicam bom ajuste, já os valores negativos indicam mau desempenho.

---

#### d) Resultados resumidos por rota

| Rota | Registros | MSE | MAE |
|------|-----------|-----|-----|
| Bela Vista-MS - UCR - Costa Rica - MS | 1840 | 0.038 | 0.084 |
| Bela Vista-MS - UEL - Rio Brilhante - MS | 854 | 0.123 | 0.169 |
| Bela Vista-MS - USL - Nova Alvorada do Sul - MS | 2031 | 0.129 | 0.231 |
| Guapiara-SP - UCP - Mirante de Paranapanema - SP | 1844 | 0.001 | 0.015 |
| Jandaia - GO - UAE - Perolândia - GO | 995 | 0.359 | 0.227 |
| Jandaia - GO - UMV - Mineiros - GO | 2555 | 0.111 | 0.285 |
| Jandaia - GO - URC - Caçu - GO | 241 | 0.002 | 0.025 |
| Uberaba-MG - UAE - Perolândia - GO | 452 | 0.000 | 0.000 |
| Uberaba-MG - UAT - Alto Taquari - MT | 67 | 0.000 | 0.000 |
| Uberaba-MG - UCP - Mirante de Paranapanema - SP | 121 | 0.000 | 0.001 |
| Uberaba-MG - UCR - Costa Rica - MS | 114 | 9.016 | 1.436 |
| Uberaba-MG - UMV - Mineiros - GO | 636 | 0.231 | 0.035 |
| Uberaba-MG - URC - Caçu - GO | 929 | 0.000 | 0.000 |
| Uberaba-MG - USL - Nova Alvorada do Sul - MS | 27 | 0.000 | 0.000 |

---

#### e) Primeiro Modelo Candidato:

*Observações sobre os resultados:*

- Em algumas rotas, os valores de MSE e MAE se apresentaram praticamente nulos, como em Uberaba_MG_UAE_Perol_ndia_GO, Uberaba_MG_UAT_Alto_Taquari_MT e Uberaba_MG_URC_Ca_u_GO. Nessas situações, o modelo realizou predições idênticas ou quase idênticas aos valores reais. Esse comportamento pode estar associado à baixa variabilidade das observações (o valor do frete log manteve-se constante na maior parte da amostra) ou ainda a um possível overfitting, especialmente em rotas com conjuntos de dados reduzidos (em alguns casos, menos de 100 registros).

- Em contraste, rotas como Guapiara_SP_UCP_Mirante_de_Paranapanema_SP apresentaram métricas bastante satisfatórias (MSE = 0.001; MAE = 0.015), refletindo previsões consistentes. Esse resultado sugere que, para tais rotas, existia uma relação mais clara entre as variáveis explicativas e a variável resposta, favorecendo o desempenho do modelo.

- Por outro lado, houve rotas desafiadoras, como Uberaba_MG_UCR_Costa_Rica_MS (MSE = 9.016; MAE = 1.436), em que o modelo demonstrou baixa capacidade preditiva. Esse cenário pode estar relacionado à presença de ruídos ou outliers nos dados, ou ainda a mudanças estruturais ao longo do tempo, considerando que a separação treino/teste preservou a ordem temporal.

- Observou-se, ainda, a relevância do tamanho amostral. Rotas com mais de 1000 registros resultaram em métricas mais estáveis e realistas, enquanto aquelas com número reduzido de observações tenderam a gerar resultados extremos — ora excessivamente favoráveis (com indícios de memorização), ora insatisfatórios.

---

Resultados exemplificativos (extraídos do código):

```Rota: <nome_rota> | MSE: <valor> | MAE: <valor> | Registros: <n>```

O desenvolvimento do modelo LightGBM Regressor permitiu explorar de forma estruturada a relação entre as variáveis numéricas do processo de transporte e o valor do frete transformado em logaritmo. A preparação dos dados, incluindo conversão de tipos, padronização de nomes e segmentação por rotas, garantiu consistência e permitiu analisar individualmente cada rota.

Os resultados mostraram que o modelo apresentou desempenho variável entre as rotas: algumas com baixa variabilidade de valores foram quase memorizadas pelo modelo (MSE/MAE ≈ 0), enquanto outras apresentaram previsões consistentes e robustas, indicando boa relação entre features e variável alvo. Rotas com poucos registros ou presença de outliers revelaram limitações, evidenciando a importância da quantidade e qualidade dos dados para o aprendizado do modelo.

Dessa forma, o LightGBM mostrou-se uma base sólida para o problema, permitindo identificar padrões previsíveis e destacando rotas que exigem atenção especial, seja em termos de coleta de dados, pré-processamento ou calibração de hiperparâmetros. Esse modelo candidato fornece subsídios importantes para etapas futuras de refinamento e avaliação de modelos preditivos de preço de frete.

---

### 2. Random Forest Regression

O **Random Forest Regressor** foi selecionado como segundo candidato por sua robustez em problemas de regressão, capacidade de capturar relações não lineares e menor propensão a overfitting em comparação com modelos de árvore única. No experimento, o modelo foi configurado com **50 estimadores (`n_estimators=50`)** e semente fixa (`random_state=42`), sendo treinado de forma independente para cada rota, preservando a ordem temporal dos dados na divisão treino/teste.

---

### a) Organização dos Dados

- **Base utilizada**: `base_numerical.csv`, contendo apenas variáveis numéricas relacionadas ao processo de transporte e ao valor do frete.  
- **Pré-processamento realizado**:  
  - Conversão de todas as colunas para tipo *float*;  
  - Padronização dos nomes (remoção de caracteres especiais);  
  - Identificação das colunas `rotas_*`, utilizadas apenas como filtros de segmentação.  
- **Divisão em conjuntos**: para cada rota com pelo menos **10 registros**, os dados foram separados em **Treinamento (70%)** e **Teste (30%)**, mantendo a ordem temporal (`shuffle=False`).  
- **Rotas descartadas**:  
  - PRATÁPOLIS - UAE - PEROLÂNDIA - GO (8 registros);  
  - PRATÁPOLIS - UEL - RIO BRILHANTE - MS (1 registro);  
  - UBERABA-MG - UEL - RIO BRILHANTE - MS (5 registros).  

---

### b) Modelagem para o Problema

A modelagem foi supervisionada, com abordagem de regressão, tendo como objetivo prever o valor transformado em logaritmo:

- **Variável alvo (target)**: `valor_cte_sem_imposto_log`  
- **Features utilizadas**: todas as variáveis numéricas, exceto a variável alvo e as colunas `rotas_*`.  
- **Justificativa**: as variáveis numéricas capturam dimensões relevantes para a precificação do frete (distância, peso, pedágios, tipo de carga etc.).  

O **Random Forest Regressor**, baseado em ensembles de árvores de decisão, foi escolhido por:  
- Capturar relações não lineares complexas;  
- Reduzir variância ao combinar múltiplas árvores;  
- Ser menos sensível a outliers e ruídos.  

---

#### c) Métricas Relacionadas ao Modelo

As mesmas métricas foram utilizadas para manter comparabilidade com o LightGBM:

- **MSE (Mean Squared Error)** – penaliza erros grandes.  
- **MAE (Mean Absolute Error)** – interpretável em termos absolutos.  
- **R² (Coeficiente de Determinação)** – proporção da variância explicada pelo modelo.  

---

#### d) Resultados resumidos por rota

| Rota | Registros | MSE | MAE |
|------|-----------|-----|-----|
| Bela Vista-MS - UAT - Alto Taquari - MT | 529 | 0.001 | 0.029 |
| Bela Vista-MS - UCR - Costa Rica - MS | 1840 | 0.005 | 0.007 |
| Bela Vista-MS - UEL - Rio Brilhante - MS | 854 | 0.048 | 0.104 |
| Bela Vista-MS - USL - Nova Alvorada do Sul - MS | 2031 | 0.027 | 0.070 |
| Guapiara-SP - UAE - Perolândia - GO | 74 | 0.028 | 0.127 |
| Guapiara-SP - UAT - Alto Taquari - MT | 963 | 0.026 | 0.047 |
| Guapiara-SP - UCP - Mirante de Paranapanema - SP | 1844 | 0.000 | 0.000 |
| Guapiara-SP - UCR - Costa Rica - MS | 814 | 0.006 | 0.068 |
| Guapiara-SP - UMV - Mineiros - GO | 146 | 0.004 | 0.045 |
| Guapiara-SP - URC - Caçu - GO | 148 | 0.036 | 0.172 |
| Jandaia - GO - UAE - Perolândia - GO | 995 | 0.287 | 0.143 |
| Jandaia - GO - UMV - Mineiros - GO | 2555 | 0.016 | 0.093 |
| Jandaia - GO - URC - Caçu - GO | 241 | 0.000 | 0.007 |
| Pratapolis - UCP - Mirante de Paranapanema - SP | 30 | 0.000 | 0.000 |
| Pratapolis - USL - Nova Alvorada do Sul - MS | 26 | 0.000 | 0.000 |
| Uberaba-MG - UAE - Perolândia - GO | 452 | 0.000 | 0.000 |
| Uberaba-MG - UAT - Alto Taquari - MT | 67 | 0.000 | 0.000 |
| Uberaba-MG - UCP - Mirante de Paranapanema - SP | 121 | 0.000 | 0.000 |
| Uberaba-MG - UCR - Costa Rica - MS | 114 | 9.017 | 1.436 |
| Uberaba-MG - UMV - Mineiros - GO | 636 | 0.231 | 0.035 |
| Uberaba-MG - URC - Caçu - GO | 929 | 0.000 | 0.000 |
| Uberaba-MG - USL - Nova Alvorada do Sul - MS | 27 | 0.000 | 0.000 |

---

#### e) Observações sobre os resultados

- **Rotas com desempenho quase perfeito (MSE/MAE ≈ 0):** em várias rotas (ex.: Uberaba-MG - UAE - Perolândia - GO, Guapiara-SP - UCP - Mirante de Paranapanema - SP), o modelo previu valores idênticos ou quase idênticos aos reais. Isso sugere **baixa variabilidade nos dados** ou possível **overfitting em amostras pequenas**.  

- **Rotas com bom desempenho consistente:** Bela Vista-MS - UCR - Costa Rica - MS (MSE=0.005, MAE=0.007) e Guapiara-SP - UAT - Alto Taquari - MT (MSE=0.026, MAE=0.047) apresentaram previsões robustas.  

- **Rotas desafiadoras:** Uberaba-MG - UCR - Costa Rica - MS (MSE=9.017; MAE=1.435) repetiu o mesmo problema observado no LightGBM, possivelmente causado por outliers ou mudanças estruturais ao longo do tempo.  

- **Influência do tamanho da amostra:** rotas com milhares de registros apresentaram métricas estáveis (ex.: Jandaia - GO - UMV - Mineiros - GO), enquanto rotas pequenas tiveram resultados extremos (ora métricas nulas, ora fracas).  

---

### Conclusão sobre o Random Forest

O Random Forest Regressor demonstrou ser uma alternativa competitiva ao LightGBM, fornecendo previsões consistentes em várias rotas. Em rotas com maior volume de registros e boa variabilidade, o modelo teve desempenho robusto e generalizou bem. Já em rotas com poucos registros ou valores constantes, as métricas foram próximas de zero ou inconsistentes.  

Assim como o LightGBM, o Random Forest mostrou-se um **candidato sólido**, reforçando a importância de:  
- Melhorar a coleta e qualidade dos dados;  
- Ajustar hiperparâmetros por rota;  
- Tratar rotas pequenas de forma diferenciada.  

Esse modelo fornece evidências adicionais para identificar padrões de precificação de frete e complementar a análise comparativa entre diferentes algoritmos de regressão.  

---

### III) Modelos Alternativos

*Modelos testados, mas que não serão usados*

### 1. Multiple Linear Regression

O modelo de Regressão Linear Múltipla foi testado como candidato para estimar o valor do frete (transformado em log). Esse modelo é simples e interpretável, servindo como baseline para comparação com modelos mais complexos. Cada rota foi modelada individualmente, mantendo a ordem temporal dos registros para evitar vazamento de informação.

**a) Configuração e Pré-processamento:**

- Algoritmo: LinearRegression do sklearn.

- Divisão treino/teste: 70%/30%, sem embaralhamento (shuffle=False).

- Features: todas as variáveis numéricas da base, exceto valor_cte_sem_imposto_log (target) e colunas de rota (rotas_*).

- Pré-processamento: conversão de tipos, dummy encoding para categóricas, remoção de colunas irrelevantes.

---

#### b) Resultados das Métricas por Rota

| Rota                                         | Registros | MSE    | RMSE  | MAE   | R²          |
|---------------------------------------------|-----------|--------|-------|-------|------------|
| Bela Vista-MS - UCR - Costa Rica - MS       | 1840      | 0.080  | 0.283 | 0.107 | 0.150      |
| Bela Vista-MS - UEL - Rio Brilhante - MS   | 854       | 0.167  | 0.409 | 0.173 | -0.058     |
| Bela Vista-MS - USL - Nova Alvorada do S    | 2031      | 0.258  | 0.508 | 0.143 | -1.016     |
| Guapiara-SP - UCP - Mirante de Paranapanema | 1844      | 8.138  | 2.853 | 2.126 | -2485040.269 |
| Jandaia - GO - UAE - Perolândia - GO        | 995       | 0.376  | 0.613 | 0.219 | -0.043     |
| Jandaia - GO - UMV - Mineiros - GO          | 2555       | 0.050  | 0.225 | 0.188 | -0.328     |
| Jandaia - GO - URC - Caçu - GO              | 241       | 0.001  | 0.035 | 0.030 | 0.924      |
| Uberaba-MG - UAE - Perolândia - GO          | 452       | 0.000  | 0.000 | 0.000 | -0.144     |
| Uberaba-MG - UAT - Alto Taquari - MT        | 67        | 0.000  | 0.000 | 0.000 | -169.398   |
| Uberaba-MG - UCP - Mirante de Paranapane    | 121       | 0.000  | 0.001 | 0.001 | -6.623     |
| Uberaba-MG - UCR - Costa Rica - MS          | 114       | 9.017  | 3.003 | 1.435 | -0.296     |
| Uberaba-MG - UMV - Mineiros - GO            | 636       | 0.231  | 0.480 | 0.035 | -0.005     |
| Uberaba-MG - URC - Caçu - GO                | 929       | 0.000  | 0.001 | 0.001 | -0.064     |
| Uberaba-MG - USL - Nova Alvorada do Sul     | 27        | 0.000  | 0.000 | 0.000 | -0.107     |

- Algumas rotas apresentaram R² negativos ou métricas extremas, indicando baixa capacidade de predição e sensibilidade a outliers.

- Rotas com poucos registros ou alta variabilidade geraram resultados inconsistentes.

- Em rotas com dados mais estáveis, o modelo apresentou desempenho aceitável, mas ainda inferior a modelos baseados em árvores.

---

A Regressão Linear Múltipla funcionou como baseline, fornecendo previsões rápidas e interpretáveis. Entretanto, apresentou limitações claras em rotas com alta variabilidade, poucos registros ou presença de outliers. Esses resultados reforçam a necessidade de modelos mais robustos e não-lineares (como LightGBM) para capturar relações complexas entre features e valor do frete.

---

### 2. KNN Regressor + PCA

O modelo KNN Regressor foi testado em combinação com PCA (95% da variância) para reduzir dimensionalidade e treinar rotas individualmente.  

O objetivo era estimar o valor do frete transformado em logaritmo (`valor_cte_sem_imposto_log`) com base nas variáveis numéricas.

#### a) Organização dos Dados:
- Base utilizada: base_numerical.csv
- Pré-processamento:
  - Remoção das colunas de rota (rotas_*) e do target
  - Padronização das variáveis numéricas (StandardScaler)
  - Redução de dimensionalidade via PCA (95% da variância)
- Divisão treino/teste: 80% / 20% por rota, mantendo ordem temporal

#### b) Modelagem:
- Algoritmo: KNN Regressor (n_neighbors=5)
- Variável alvo: valor_cte_sem_imposto_log
- Features: componentes principais após PCA

#### c) Observações:

- O desempenho foi instável entre rotas, com R² negativo em diversas situações.  
- Rotas com poucos registros ou alta variabilidade resultaram em métricas extremas.  
- Apesar de capturar relações simples entre features e target, o modelo não foi considerado adequado para produção.  


O KNN Regressor + PCA serviu como teste exploratório, mas não apresentou desempenho consistente para previsões de frete logaritmo, sendo descartado como modelo candidato para implementação.

---

### 3. KMeans Clustering

O modelo KMeans foi testado para agrupar registros de cada rota com base nas variáveis numéricas, após padronização e sem considerar as colunas de rota. Portanto, o objetivo era explorar possíveis padrões ou segmentos dentro de cada rota.

#### a) Organização dos Dados:
- Base utilizada: base_numerical.csv
- Pré-processamento:
  - Remoção das colunas de rota (rotas_*)
  - Padronização das variáveis numéricas (StandardScaler)
  - Redução para 2 componentes via PCA apenas para visualização dos clusters
- Rotas analisadas individualmente, pulando rotas com menos de 10 registros

#### b) Modelagem:
- Algoritmo: KMeans
- Determinação do melhor número de clusters (k) usando Silhouette Score
- Clusters gerados individualmente por rota

#### c) Métricas de Avaliação:
- Inertia: soma das distâncias ao quadrado dos pontos ao centróide
- Silhouette Score: qualidade dos clusters (quanto mais próximo de 1, melhor)
- Davies-Bouldin Index: menor valor indica clusters mais distintos
- Calinski-Harabasz Index: maior valor indica clusters mais compactos e separados

#### d) Observações
- O KMeans identificou grupos internos em cada rota, mas não fornece previsões de valor do frete.
- Algumas rotas com poucos registros tiveram clusters instáveis ou métricas pouco confiáveis.
- As métricas indicam qualidade variável de clusterização entre as rotas, sendo melhor para rotas com mais dados e menos ruído.
- Este modelo serviu para análise exploratória e segmentação, mas não é adequado para previsão de preço de frete, sendo descartado como modelo candidato.

---

### 4. MPL Regressor

O modelo MLP Regressor foi testado por rota, preservando a ordem temporal dos dados, com ajuste de hiperparâmetros via GridSearchCV.

---

#### a) Organização dos Dados:

- Base utilizada: `base_numerical.csv`
- Pré-processamento:
  - Remoção do target valor_cte_sem_imposto_log e das colunas `rotas_*` do conjunto de features
  - Padronização com RobustScaler (menos sensível a outliers)
- Divisão em conjuntos por rota:
  - Treinamento: 70%
  - Teste: 30%
  - Ordem temporal mantida (shuffle=False)

---

#### b) Modelagem:

- Variável alvo: `valor_cte_sem_imposto_log`
- Features: todas as variáveis numéricas, exceto o target e colunas de rota
- Algoritmo: MLP Regressor (rede neural multi-layer perceptron)
- Hiperparâmetros testados:
  - hidden_layer_sizes: [(50,), (100,), (100, 50)]
  - activation: ['relu', 'tanh']
  - learning_rate_init: [0.001, 0.01]
  - max_iter: [500, 1000]
- Objetivo: estimar o valor do frete transformado em logaritmo por rota

---

#### c) Observações:

- O desempenho foi altamente variável entre as rotas, com R² negativo em diversas situações.  
- Algumas rotas com poucos registros ou alta variabilidade apresentaram métricas extremas.  
- Apesar de capturar relações complexas entre features e target, o modelo não apresentou desempenho consistente e, para algumas rotas, falhou em generalizar.  
- O MLP Regressor serviu como teste exploratório, mas não se mostrou adequado para implementação em produção para previsão de frete logaritmo.

---

### 5. Lasso Regression

O modelo Lasso Regression foi testado como alternativa de regressão linear regularizada, com o objetivo de prever o preço do frete a partir das variáveis numéricas. O Lasso aplica penalização L1, que tende a zerar coeficientes irrelevantes, realizando ao mesmo tempo seleção de variáveis e regularização.

---

#### a) Organização dos Dados

- Base utilizada: `base_numerical.csv`
- Pré-processamento:
  - Remoção das colunas de rota (`rotas_*`) e da variável-alvo (`valor_cte_sem_imposto_log`)
  - Padronização dos dados numéricos via `StandardScaler`
- Divisão dos dados: treino e teste (70%/30%), preservando a ordem temporal
- Rotas analisadas individualmente, descartando aquelas com menos de 10 registros

---

#### b) Modelagem

- Algoritmo: Lasso Regression
- Implementação via:
  ```python
  make_pipeline(StandardScaler(), Lasso(alpha=0.1, random_state=42))

---

#### c) Métricas de Avaliação

- **MSE (Mean Squared Error)**: Mede o erro quadrático médio entre os valores reais e previstos. Penaliza mais erros maiores.  
- **MAE (Mean Absolute Error)**: Mede o erro médio absoluto entre os valores reais e previstos. Mais interpretável em termos absolutos.  
- **Comparação visual**: Gráficos de linha comparando valores reais (`y_test`) e previstos (`y_pred`) para cada rota, considerando até 200 pontos por rota.


### 6. XGBoost Regression

O modelo XGBoost Regression foi testado por rota como alternativa de regressão baseada em árvores de decisão, visando prever o preço do frete a partir das variáveis numéricas. O XGBoost combina boosting e regularização, permitindo capturar relações complexas e reduzir overfitting.

#### a) Organização dos Dados

- **Base utilizada**: `base_numerical.csv`
- **Pré-processamento**:
  - Remoção do target `valor_cte_sem_imposto_log` e das colunas `rotas_*` do conjunto de features
- **Divisão por rota**:
  - Treinamento: 70%
  - Teste: 30%
  - Ordem temporal preservada (`shuffle=False`)
- Rotas com menos de 10 registros foram descartadas

#### b) Modelagem

- **Variável alvo**: `valor_cte_sem_imposto_log`
- **Features**: todas as variáveis numéricas (exceto target e colunas de rota)
- **Algoritmo**: `XGBRegressor`
- **Hiperparâmetros utilizados**:
  - `n_estimators=100`
  - `learning_rate=0.1`
  - `max_depth=6`
  - `subsample=0.8`
  - `colsample_bytree=0.8`
  - `random_state=42`
- Modelos treinados e avaliados separadamente por rota

#### c) Métricas de Avaliação

- **MSE (Mean Squared Error)**: erro quadrático médio entre valores reais e previstos
- **RMSE (Root Mean Squared Error)**: raiz do MSE, interpretável na mesma escala do target
- **MAE (Mean Absolute Error)**: erro médio absoluto
- **R² (Coeficiente de Determinação)**: indica o quanto da variância do target é explicada pelo modelo
- Comparação visual: gráficos de linha comparando valores reais (`y_test`) e previstos (`y_pred`) para cada rota (até 200 pontos)

---


#### 4.4. Comparação de Modelos
Esta subseção (4.4) descreve a avaliação dos modelos preditivos do projeto Track Vision, realizado pelo grupo EtaNóis. O foco está na escolha e justificativa das métricas utilizadas, bem como na análise de três modelos candidatos, seus ajustes de hiperparâmetros e resultados alcançados, visando selecionar a alternativa mais adequada ao contexto do problema.

No processo de avaliação dos modelos candidatos, foram utilizadas três métricas principais: Mean Absolute Error (MAE), Root Mean Squared Error (RMSE) e Coeficiente de Determinação (R²). Cada uma delas apresenta características complementares para mensurar a qualidade das previsões no contexto do problema.

O MAE corresponde à média dos erros absolutos entre os valores reais e os previstos pelo modelo. Essa métrica indica, em termos monetários, quanto o modelo erra em média em cada previsão, o que a torna extremamente relevante para o projeto Track Vision. Por exemplo, um MAE de R$ 220 significa que, a cada frete previsto, o modelo apresenta em média uma diferença de R$ 220 em relação ao valor real. Essa interpretação direta em reais é fundamental para apoiar gestores na análise de impacto financeiro das previsões.

Já o RMSE é obtido a partir da raiz quadrada da média dos erros ao quadrado, o que faz com que penalize mais fortemente grandes discrepâncias. Ele é útil para avaliar se o modelo apresenta dificuldades em lidar com fretes atípicos ou sazonais, nos quais desvios mais elevados podem comprometer negociações estratégicas.

Por fim, o R² mede a proporção da variabilidade dos valores de frete que é explicada pelo modelo, assumindo valores entre 0 e 1. Um R² próximo de 1 indica que o modelo consegue capturar adequadamente os padrões gerais dos dados. No entanto, apesar de fornecer uma boa noção de ajuste global, essa métrica não traduz o erro em termos financeiros.

Dessa forma, embora o RMSE e o R² tenham sido calculados para complementar a análise de robustez e explicabilidade dos modelos, optou-se por utilizar o MAE como métrica principal de comparação. Isso porque o MAE permite traduzir o desempenho dos modelos em valores diretamente interpretáveis para o negócio, respondendo de forma objetiva à questão: “em média, quanto o modelo erra na previsão do valor do frete em reais?”. Assim, o modelo que apresentar o menor MAE será considerado o mais adequado para a entrega final do projeto, pois fornece maior clareza e aplicabilidade prática à tomada de decisão logística.

## Análises por quilómetros (para os selecionados)

### LightGBM

#### a) Funcionamento no projeto
O LightGBM também usa boosting, mas otimizado para velocidade e escalabilidade. A quilometragem é transformada em bins por histogramas, permitindo detectar relações complexas, por exemplo, custo que cresce rápido até certo ponto e depois estabiliza.

#### b) Organização dos Dados
Seguiu a mesma estrutura do XGBoost:
Base utilizada: base_numerical.csv

Pré-processamento: remoção da variável alvo e colunas de rota


#### c) Modelagem
Variável alvo: valor_cte_sem_imposto_log

Algoritmo: LGBMRegressor

Hiperparâmetros:
subsample → usamos para treinar cada árvore com apenas parte dos dados. Isso aumenta a aleatoriedade, reduz overfitting e melhora a generalização.

num_leaves → controla o número máximo de folhas em cada árvore. Mais folhas permitem capturar padrões complexos, mas aumentam o risco de overfitting.

n_estimators → define o número de árvores no modelo. Mais árvores tornam o resultado mais estável, porém aumentam o tempo de treino.

max_depth → limita a profundidade máxima das árvores. Isso impede que o modelo fique muito complexo e memorize os dados.

learning_rate → taxa de aprendizado que controla o peso de cada nova árvore. Valores menores deixam o treino mais lento, mas melhoram a precisão final.

Hiperparâmetros globais : subsample: 0.8, num_leaves: 50, n_estimators: 300, max_depth: 5, learning_rate: 0.1


#### d) Métricas de Avaliação
R² = 0,651


MSE = 3.179


RMSE = 1.783


MAE = 1.005


#### e) Justificativa
Apesar de desempenho inferior ao XGBoost, manteve resultados satisfatórios com maior velocidade de treinamento. É competitivo e viável em cenários de maior escala de dados, servindo como alternativa sólida.



### XGBoost Regression

#### a) Funcionamento no projeto
O XGBoost constrói árvores de decisão sequenciais que corrigem os erros das anteriores, usando boosting e regularização. A quilometragem entra como variável-chave para criar divisões que capturam padrões não lineares, como saltos de custo em determinados intervalos de distância.
#### b) Organização dos Dados
Base utilizada: base_numerical.csv

Pré-processamento: remoção da variável alvo (valor_cte_sem_imposto_log) e das colunas de rota (rotas_*) do conjunto de features

#### c) Modelagem
Variável alvo: valor_cte_sem_imposto_log

Features: todas as variáveis numéricas (exceto target e colunas de rota)

Algoritmo: XGBRegressor

Hiperparâmetros:
subsample → controla a fração de dados usada em cada árvore. Ajuda a reduzir overfitting e aumenta a robustez do modelo.

n_estimators → número de árvores adicionadas no processo de boosting. Mais árvores melhoram a performance, mas aumentam o custo de treino.

max_depth → profundidade máxima das árvores. Limitar evita que o modelo decore os dados.

learning_rate → controla a contribuição de cada árvore no resultado final. Valores menores exigem mais árvores, mas trazem mais precisão.

colsample_bytree → fração de variáveis (features) usadas para cada árvore. Isso gera diversidade e diminui correlação entre as árvores.

Melhores hiperparâmetros globais: subsample: 0.8, n_estimators: 500, max_depth: 6, learning_rate: 0.01, colsample_bytree: 0.6

#### d) Métricas de Avaliação
R² = 0,713 → melhor explicação da variabilidade dos dados

MSE = 2.615

RMSE = 1.617

MAE = 0.949

Gráficos comparativos (valores reais vs previstos)


#### e) Justificativa
O XGBoost foi o modelo de melhor desempenho, combinando precisão, consistência e eficiência computacional. É amplamente utilizado em problemas tabulares e se mostrou a principal escolha do projeto.



### Random Forest

#### a) Funcionamento no projeto
O Random Forest cria múltiplas árvores independentes (bagging) e combina as previsões. A quilometragem aparece como variável de divisão em várias árvores, e a média final suaviza variações extremas.

#### b) Organização dos Dados
Mesmo padrão aplicado aos demais modelos:
Base utilizada: base_numerical.csv


Pré-processamento: exclusão do target e colunas de rota

#### c) Modelagem
Variável alvo: valor_cte_sem_imposto_log

Algoritmo: RandomForestRegressor

Hiperparâmetros:
n_estimators → usamos para aumentar a estabilidade do modelo. Quanto mais árvores, menor a chance de um resultado enviesado por amostras específicas.

max_depth → evita que as árvores cresçam demais e decorem os dados (overfitting). Limitar a profundidade ajuda a generalizar melhor.

min_samples_split → garante que nós só sejam divididos quando houver exemplos suficientes, evitando divisões muito específicas que não generalizam.

min_samples_leaf → impede folhas com poucos exemplos, o que reduz a variância do modelo e melhora a robustez.

max_features → controla a diversidade entre as árvores. Usar apenas parte das variáveis em cada divisão aumenta a aleatoriedade e diminui correlação entre as árvores.

bootstrap → permite que cada árvore seja treinada em uma amostra diferente dos dados, o que gera mais diversidade e ajuda a reduzir overfitting.


Melhores hiperparâmetros globais: n_estimators: 300, min_samples_split: 2, min_samples_leaf: 1, max_features: sqrt, max_depth: 20, bootstrap: True


#### d) Métricas de Avaliação
R² = 0,504

MSE = 4.302

RMSE = 2.073

MAE = 1.214

#### e) Justificativa
Embora menos preciso que os algoritmos de boosting, foi mantido como baseline robusto. Ajudou a evidenciar o ganho de performance dos modelos mais sofisticados e reforçou a validade dos resultados.



## Modelos avaliados  
Foram testados e comparados diferentes modelos de regressão:  

- **LightGBM**  
- **Random Forest**  
- **XGBoost**  
- **Regressão Linear Múltipla**  
- **Lasso Regression**  
- **KNN + PCA**  
- **MLP Regressor**  

A avaliação considerou as seguintes métricas:  

- **MSE (Erro Quadrático Médio)**  
- **MAE (Erro Absoluto Médio)**  
- **R² (Coeficiente de Determinação)**  
- **Número de registros por rota**, para evitar conclusões enviesadas em amostras pequenas.  

---

## Processo de seleção dos 3 melhores modelos  
Inicialmente, os modelos foram avaliados **por rota**, garantindo que o desempenho fosse consistente em diferentes contextos.  
A análise conjunta das métricas (MSE, MAE, R² e volume de dados por rota) permitiu identificar os três modelos com melhor equilíbrio entre precisão, robustez e consistência.  

Na etapa seguinte, esses três modelos serão ajustados **em nível global** (e não mais por rota).  
Entre eles, será escolhido o modelo final com base no melhor desempenho agregado.  

---

## Justificativa dos 3 modelos selecionados  

### LightGBM  
- Obteve um MAE de 1.005, bastante próximo do resultado do XGBoost, evidenciando também previsões precisas.
- Seus valores de MSE (3.179), RMSE (1.783) e R² = 0,651 reforçam desempenho consistente, ainda que inferior ao XGBoost.
- O modelo é otimizado para grandes volumes de dados e alta velocidade de treinamento, o que o torna vantajoso em cenários de escalabilidade.
- Foi selecionado pela boa relação entre performance e eficiência, servindo como alternativa competitiva ao XGBoost.
### Random Forest  
- O modelo apresentou um MAE de 1.403, o que garante previsões em nível aceitável para comparação com os algoritmos de boosting.
- Com MSE de 4.519 e R² = 0,504, fornece uma base sólida que permite medir de forma clara os ganhos de desempenho obtidos pelos modelos mais avançados.
- O Random Forest é reconhecido por sua simplicidade, relativa interpretabilidade e resistência a overfitting, justificando sua inclusão como referência.
### XGBoost  
- Apresentou o menor erro absoluto médio (MAE = 0,949), o que indica previsões muito próximas dos valores reais. Essa métrica é importante pois reflete, em termos práticos, o erro médio cometido a cada previsão.
- Também apresentou os menores valores de MSE (2.615) e RMSE (1.617), além de um R² = 0,713, confirmando boa capacidade explicativa da variabilidade dos dados.
- Além dos números, o XGBoost é reconhecido por sua eficiência computacional e pela habilidade em lidar com dados tabulares complexos, sendo amplamente adotado em cenários reais e competições. 


## 4.5. Avaliação

### 4.5.1. Solução Final e Justificativa da Escolha do Modelo

Após a análise comparativa entre os modelos de regressão testados, foi decidido que o XGBoost é a melhor opção por apresentar o melhor desempenho geral nas métricas avaliadas.
 O modelo obteve resultados consistentes, com R² = 0,937, MSE = 496.391,7, RMSE = 704,5 e MAE = 349,5, demonstrando excelente capacidade de generalização e precisão nas predições.

Essa escolha está alinhada aos objetivos do projeto, que envolvem estimar valores de frete de maneira precisa e estável para apoiar a definição de preços e otimizar a operação logística.

 O modelo XGBoost se mostrou adequado por lidar bem com dados reais de transporte, que incluem diferentes variáveis numéricas e categóricas, além de relações não lineares entre distância, peso e tipo de carga.

Além disso, o modelo atende às necessidades dos principais usuários, analistas de logística e gestores de transporte, ao oferecer previsões rápidas, com boa capacidade de interpretação e fácil integração aos sistemas internos da empresa.

 Essas características tornam o XGBoost uma solução eficiente sendo melhor que os outros métodos testados, como a Regressão Linear e o Random Forest, apresentando um melhor desempenho.

---

### 4.5.2. Plano de Contingência para Falhas nas Predições

Para mitigar eventuais falhas do modelo, foi definido um plano de contingência baseado em camadas de segurança operacional:

#### Monitoramento Contínuo de Desempenho:

 As métricas MAE e RMSE devem ser avaliadas e acompanhadas periodicamente. Caso o erro médio ultrapasse um limite pré-definido (por exemplo, +15% do valor histórico), será de extrema importância uma reavaliação do modelo.

#### Re-treinamento Periódico:

 O modelo deve ser reavaliado e re-treinado a cada 6 meses, incorporando novas rotas, pesos e valores de frete para manter um bom desempenho.

---

### 4.5.3. Explicabilidade do Modelo

A análise da explicabilidade foi conduzida com base no gráfico de importância das variáveis (Feature Importance) gerado pelo XGBoost.
 Os resultados indicam que as variáveis com maior impacto nas predições de frete são:


<div align="center"><sub>Figura 13: Grafico de importancia das variaveis</sub></div>

![Grafico de importancia das variaveis](https://res.cloudinary.com/dt8qannja/image/upload/v1759966963/importancia-variaveis_dzlfbr.png)
<div align="center"><sup>Fonte: Grupo EtaNóis, autoral (2025)</sup></div>

Este gráfico mostra uma representação da importância de cada variável para a predição de nosso modelo, respectivamente da primeira à última sendo da com mais impacto até a com menos.

Esses resultados reforçam a coerência do modelo com o entendimento de negócio: o custo de transporte está diretamente relacionado à distância e ao peso da carga, sendo influenciado adicionalmente por fatores logísticos como o fornecedor e o centro (usina).

---

### 4.5.4. Verificação das Hipóteses e Conclusão

As hipóteses estabelecidas na fase inicial do projeto foram confirmadas:

- H1: É possível prever o valor de frete com base em variáveis operacionais → Aceita, com R² = 0,937 indicando excelente explicação da variabilidade dos dados.


- H2: Modelos baseados em árvores (como XGBoost) apresentam desempenho superior à regressão linear → Aceita, comprovado pela redução significativa de erro (MAE e RMSE menores).


- H3: A distância e o peso são os principais determinantes do custo de frete → Aceita, conforme a análise de importância das variáveis.


Dessa forma, o modelo final não apenas atingiu as metas de precisão, mas também se mostrou coerente com o contexto do negócio e aplicável em cenários reais de precificação logística.

Com base nos resultados obtidos, conclui-se que o modelo XGBoost representa a solução ideal para o problema proposto, equilibrando acurácia, estabilidade e interpretabilidade.

---

## <a name="c5"></a>5. Conclusões e Recomendações

### 5. Resultados e Recomendações

---

#### 5.1 Principais Resultados

O modelo XGBoost apresentou desempenho superior em relação às demais abordagens testadas, alcançando R² = 0,937, MAE = 349,5, MSE = 496.391,7 e RMSE = 704,5.
Esses indicadores demonstram alta precisão e estabilidade nas predições, confirmando a capacidade do modelo de representar adequadamente a variabilidade dos custos de frete.

A análise de importância das variáveis mostrou que distância e peso da carga são os fatores com maior influência no valor final do frete, seguidos por variáveis operacionais como centro (usina) e fornecedor. Esses resultados reforçam a coerência do modelo com a lógica do negócio e validam sua utilização em contextos logísticos reais.

---

#### 5.2 Recomendações ao Parceiro de Negócios

Com base nos resultados obtidos, recomenda-se:

- Implementar o modelo XGBoost de forma gradual, iniciando em ambiente de testes e, posteriormente, expandindo para uso operacional em decisões de precificação e planejamento logístico.

- Monitorar continuamente o desempenho do modelo por meio das métricas MAE e RMSE, a fim de detectar variações que indiquem necessidade de revisão.

- Realizar re-treinamentos semestrais, incorporando novos dados de rotas, distâncias e valores de frete para manter a aderência às mudanças de mercado.

- Manter supervisão humana nas decisões de alto impacto, garantindo que as previsões sejam usadas como apoio estratégico e não como substituto da análise técnica.

- Disponibilizar um manual de usuário (a ser incluído nos anexos), com instruções detalhadas sobre carregamento de dados, leitura de resultados, interpretação de gráficos e procedimentos de atualização do modelo.

---

#### 5.3 Próximos Passos

Para aprimorar a solução e ampliar sua aplicabilidade, recomenda-se:

Integrar Inteligência Artificial ao front-end, permitindo que o sistema reconheça, interprete e trate automaticamente as tabelas enviadas pelos usuários (por exemplo, identificando colunas, corrigindo formatos e sugerindo preenchimentos).
Essa camada de IA traria maior autonomia e usabilidade à aplicação, reduzindo erros de entrada e ampliando a acessibilidade para públicos não técnicos.

---

## <a name="c6"></a>6. Frontend

### 6. Documentação do Frontend – Plataforma TrackVision

---

### 6.1. Visão Geral do Projeto

O TrackVision é uma plataforma projetada para visualizar e analisar as previsões de um modelo de machine learning focado em custos de frete. A interface permite que os usuários façam o upload de dados, explorem as previsões de forma interativa e extraiam insights sobre os principais fatores que influenciam os custos.

---

### 6.2. Tela de Upload

Esta é a tela inicial da aplicação, onde o usuário fornece os dados que serão utilizados para a previsão.

**Funcionalidades:**

  * **Upload da Base para Previsão:** O usuário pode arrastar e soltar (`Drag and drop`) ou selecionar um arquivo do seu computador clicando em "Browse files".
  * **Formatos Aceitos:** A plataforma aceita arquivos nos formatos `.CSV` ou `.XLSX`.
  * **Requisitos do Arquivo:** O arquivo de entrada deve conter as colunas "Mês" ou "Data da Emissão" para o correto processamento.
  * **Limite:** O tamanho do arquivo é limitado a 200MB.

<div align="center"><sub>Figura 1: Tela de Upload</sub></div>

![Imagem 1](https://res.cloudinary.com/dtpyeuplz/image/upload/v1759976449/5_mprlti.jpg)
<div align="center"><sup>Fonte: Grupo EtaNóis, autoral (2025)</sup></div>

-----

### 6.3. Dashboard de Resultados

Após o processamento dos dados, o usuário é direcionado para o dashboard principal, que consolida todas as informações e previsões geradas. O dashboard é dividido em uma barra de destaques e várias abas de análise.

<div align="center"><sub>Figura 2: Tela Inicial</sub></div>

![Imagem 2](https://res.cloudinary.com/dtpyeuplz/image/upload/v1759976440/1_zpfxc2.jpg)
<div align="center"><sup>Fonte: Grupo EtaNóis, autoral (2025)</sup></div>

#### 6.3.1 Destaques do Horizonte Selecionado

O cabeçalho do dashboard apresenta os indicadores-chave (KPIs) mais importantes da previsão de forma consolidada.

  * **Média prevista:** O valor médio previsto para o frete em R$/ton para todo o período analisado. No exemplo, **R$ 1.363,88\*\*.
  * **Faixa (mín-máx):** O intervalo entre o valor mínimo e máximo previsto, indicando a amplitude das previsões. No exemplo, de **R$ 834,30** a **R$ 3.101,20**.
  * **Registros usados:** O número total de registros (linhas) do arquivo que foram utilizados pelo modelo para gerar as previsões. No exemplo, **57.221**.
  * **Variação mensal:** A variação percentual média de um mês para o outro. No exemplo, uma queda de **4.2% m/m**.


#### 6.3.2. Aba: Visão Geral

Esta aba apresenta uma análise macro, comparando dados históricos com as previsões futuras.

  * **Gráfico "Histórico vs Previsão (Média Mensal)":**
      * **Linha Azul (Histórico):** Mostra a média mensal dos valores de frete (R$/ton) que ocorreram no passado.
      * **Linha Laranja (Previsão - Média):** Exibe a média mensal dos valores de frete (R$/ton) prevista pelo modelo para os meses futuros.
      * **Eixos:** O eixo X representa a linha do tempo (Mês/Ano) e o eixo Y representa o valor do frete em R$/ton.

---

### 6.4 Aba: Tabela Mensal

Fornece uma visão tabular e detalhada das previsões, agregadas por mês.

<div align="center"><sub>Figura 3: tela de Tabela Mensal</sub></div>

![Imagem 3](https://res.cloudinary.com/dtpyeuplz/image/upload/v1759976913/2_kakdsc.jpg)
<div align="center"><sup>Fonte: Grupo EtaNóis, autoral (2025)</sup></div>

  * **Tabela "Resumo Mensal":**
      * **Colunas:** Apresenta métricas estatísticas para cada mês, como média (`media`), percentis (`p25`, `p75`), valores mínimo e máximo (`minimo`, `maximo`) e o número de registros (`registros`) para aquele mês.
  * **Funcionalidades de Exportação:**
      * **Baixar resumo mensal (CSV):** Exporta os dados agregados da tabela para um arquivo CSV.
      * **Baixar CSV completo com predições:** Exporta um arquivo CSV com todos os registros originais e suas respectivas previsões individuais.

---

### 6.5 Aba: Centros

Esta seção permite analisar as previsões com um recorte por "Centro" (possivelmente centros de custo, de distribuição ou filiais).

<div align="center"><sub>Figura 4: Aba de Centros</sub></div>

![Imagem 4](https://res.cloudinary.com/dtpyeuplz/image/upload/v1759977052/3_pfvd9l.jpg)
<div align="center"><sup>Fonte: Grupo EtaNóis, autoral (2025)</sup></div>

  * **Gráfico "Maiores médias previstas por Centro (top 15)":**
      * Exibe um gráfico de barras horizontais com os 15 centros que possuem as maiores médias de frete previstas (pred\_R$/ton).
      * Permite identificar rapidamente quais centros têm a previsão de maior custo.

---      

### 6.6 Aba: Distribuição

Mostra como as previsões estão distribuídas, ajudando a entender a concentração de valores.

<div align="center"><sub>Figura 5: Aba de Distribuições</sub></div>

![Imagem 5](https://res.cloudinary.com/dtpyeuplz/image/upload/v1759977156/4_wpxdqx.jpg)
<div align="center"><sup>Fonte: Grupo EtaNóis, autoral (2025)</sup></div>

  * **Gráfico "Distribuição das Predições (Horizonte)":**
      * É um histograma que mostra a frequência (contagem no eixo Y) de previsões em diferentes faixas de valor (pred\_R$/ton no eixo X).
      * É útil para identificar os intervalos de preços mais comuns e a presença de outliers. No exemplo, há uma grande concentração de previsões em torno de R$ 1.400/ton.

---

### 6.7 Aba: Importância

Esta aba é fundamental para a análise de interpretabilidade do modelo, pois revela quais variáveis (features) têm o maior impacto no resultado das previsões. Ela ajuda a responder "por que" o modelo está fazendo uma determinada previsão.

<div align="center"><sub>Figura 6: Aba de Importância</sub></div>

![Imagem 6](https://res.cloudinary.com/dtpyeuplz/image/upload/v1759978243/IMPORT_xshfra.jpg)
<div align="center"><sup>Fonte: Grupo EtaNóis, autoral (2025)</sup></div>

  * **Gráfico "Importância das Features (modelo)":**

      * Exibe um gráfico de barras horizontais onde cada barra representa uma variável utilizada pelo modelo.
      * O comprimento da barra é proporcional à sua importância: quanto maior a barra, mais influência aquela variável tem sobre o valor final do frete previsto.
      * **Exemplos de Features:** A análise do gráfico permite identificar fatores críticos como datas específicas (`ms_...`), tipo de safra (`safra_com-safrinha`), preço do `Diesel`, descrição do produto (`GESSO`, `CALCARIO`), `distancia_log`, e se o ano é de eleição (`ano_eleicao_presidencial`).

  * **Funcionalidade de Exportação:**

      * No final da página, a seção "Exportar" permite ao usuário **"Baixar CSV completo com predições"**, gerando um arquivo que contém os dados originais enriquecidos com as previsões do modelo.

---

### 6.8. Aba: Destaques por Mês

Esta seção oferece uma visão detalhada e focada em um mês específico do horizonte de previsão, permitindo uma análise mais granular dos resultados.

<div align="center"><sub>Figura 7: Aba de Destaques</sub></div>

![Imagem 7](https://res.cloudinary.com/dtpyeuplz/image/upload/v1759978526/DESTAQUES_veqqik.jpg)
<div align="center"><sup>Fonte: Grupo EtaNóis, autoral (2025)</sup></div>

  * **Seletor de Mês:**

      * O usuário pode escolher um mês específico do período previsto através de um menu suspenso (`dropdown`). A seleção de um mês atualiza dinamicamente os cartões de destaque abaixo.

  * **Indicadores-Chave do Mês Selecionado:**

      * Após selecionar um mês (ex: `Jun/2024`), os seguintes KPIs são exibidos:
          * **Média do mês:** O valor médio previsto para o frete especificamente naquele mês.
          * **P25 – P75:** O intervalo interquartil, mostrando a faixa de preço onde se concentram 50% das previsões do mês, excluindo os valores mais extremos.
          * **Mín – Máx:** O valor mínimo e máximo previstos para o mês selecionado.
          * **Registros:** O número total de registros ou viagens previstas para aquele mês.

---

### Conclusão

A plataforma TrackVision representa um avanço significativo na capacidade da Atvos de analisar e prever custos de frete. Por meio de uma interface intuitiva e centralizada, a ferramenta transforma dados brutos em insights estratégicos e acionáveis.

As diversas abas de análise, desde a Visão Geral que compara o histórico com as previsões, até a análise de Importância das Features que revela os principais fatores de custo, permitem que os usuários não apenas visualizem o futuro, mas também compreendam as variáveis que o influenciam. A capacidade de segmentar dados por Centros, analisar a Distribuição das previsões e exportar relatórios detalhados equipa as equipes com as informações necessárias para otimizar operações, negociar com fornecedores e aprimorar o planejamento logístico.

Assim, o TrackVision é mais do que uma ferramenta de visualização; é um ativo estratégico que capacita a tomada de decisões baseada em dados, promovendo maior eficiência e controle sobre um dos custos mais críticos da operação.

---

## <a name="c7"></a>7. Referências

## Referências

ANALYTICS VIDHYA. CRISP-DM Phase 5: Evaluation Phase. Medium, 2020. Disponível em: https://medium.com/analytics-vidhya/crisp-dm-phase-5-evaluation-phase-d7bb3c75220a. Acesso em: 11 set. 2025.

AGÊNCIA NACIONAL DO PETRÓLEO, GÁS NATURAL E BIOCOMBUSTÍVEIS (ANP).
Relatório Anual 2023. Rio de Janeiro: ANP, 2023.
Disponível em: https://www.gov.br/anp. Acesso em: 11 ago. 2025.

BANCO NACIONAL DE DESENVOLVIMENTO ECONÔMICO E SOCIAL (BNDES).
Bioenergia no Brasil: panorama e oportunidades de investimento. Rio de Janeiro: BNDES, 2022.
Disponível em: https://www.bndes.gov.br. Acesso em: 11 ago. 2025.

CONFEDERAÇÃO NACIONAL DO TRANSPORTE (CNT). Pesquisa CNT de Rodovias. 2023. Disponível em: https://cnt.org.br/pesquisa-rodovias / (pdf da pesquisa: https://static.poder360.com.br/2023/11/pesquisa-cnt-rodovia-2023.pdf).Acesso em: 11 ago. 2025.

DATA SCIENCE PM. What is CRISP DM? Data Science PM, 9 dez. 2024. Disponível em: https://www.datascience-pm.com/crisp-dm-2/. Acesso em: 8 set. 2025.

GARTNER. Predictive Analytics in Logistics: Market Trends 2023. Disponível em: https://www.gartner.com. Acesso em: 11 ago. 2025.

INSTITUTO DE PESQUISA ECONÔMICA APLICADA (IPEA). Capítulo: O agronegócio e as ferrovias em: Agricultura Brasileira: da porteira para dentro e de fora para o mundo (cap. sobre ferrovias). Brasília: IPEA, 2025. Disponível em: https://repositorio.ipea.gov.br. Acesso em: 11 ago. 2025.

MCCUE, C. Data Mining and Predictive Analysis. 2007. Disponível em: https://www.sciencedirect.com/topics/computer-science/data-understanding. Acesso em: 11 set. 2025.

MCKINSEY & COMPANY. Transforming Logistics with Predictive Models. Disponível em: https://www.mckinsey.com. Acesso em: 11 ago. 2025.

NGUYEN, Yennhi. The Deployment Phase of the CRISP-DM Methodology: A Detailed Discussion. Medium, 2023. Disponível em: https://medium.com/@yennhi95zz/6-the-deployment-phase-of-the-crisp-dm-methodology-a-detailed-discussion-f802a7cb9a0f. Acesso em: 11 set. 2025.

SCHRÖER, Christoph; KRUSE, Felix; GÓMEZ, Jorge Marx. A systematic literature review on applying CRISP-DM process model. Procedia Computer Science, v. 181, p. 526-534, 2021. Disponível em: https://www.sciencedirect.com/science/article/pii/S1877050921002416. Acesso em: 12 set. 2025.

SHARMA, Rajat. CRISP-DM Explained: A Proven Data Mining Methodology. Udacity, 13 mar. 2025. Disponível em: https://www.udacity.com/blog/2025/03/crisp-dm-explained-a-proven-data-mining-methodology.html. Acesso em: 8 set. 2025.

SHEARER, C. The CRISP-DM model: the new blueprint for data mining. Journal of Data Warehousing, Seattle, v. 5, p. 13–22, 2000.

VALE TAVARES, Maria Cristina; ALENCAR, Paulo; COWAN, Donald. A Variability-Aware Design Approach to the Data Analysis Modeling Process. 2018. Disponível em: https://arxiv.org/abs/1812.10176. Acesso em: 12 set. 2025. 

VALOR ECONÔMICO. Logística no setor sucroenergético: desafios e perspectivas. Disponível em: https://valor.globo.com. Acesso em: 11 ago. 2025.

VISAOAGRO. Ranking das maiores produtoras de açúcar e etanol do mundo. Disponível em: https://www.visaoagro.com.br. Acesso em: 11 ago. 2025.

SHEARER, C. The CRISP-DM model: the new blueprint for data mining. Journal of Data Warehousing, Seattle, v. 5, p. 13–22, 2000.







## <a name="attachments"></a>Anexos

### Análise e teste de normalidade das variáveis quantitativas

=======
Nesta subseção são apresentados os procedimentos de análise estatística aplicados ao conjunto de dados utilizado pelo grupo, com foco em duas etapas principais: teste de normalidade e escalonamento das variáveis quantitativas. O objetivo é verificar se as variáveis seguem ou não uma distribuição normal, utilizando métodos estatísticos formais e representações gráficas. Em seguida, é realizado o processo de escalonamento (normalização), garantindo que as variáveis estejam em escalas comparáveis e adequadas para a aplicação de modelos preditivos e análises posteriores.
<br>

**a) Hipóteses**

H₀ (hipótese nula): a variável segue distribuição normal.

H₁ (hipótese alternativa): a variável não segue distribuição normal.

**b) Nível de significância**

Nível de significância (α): 0,05 (5%).

Regra de decisão:

Se p ≥ 0,05 → não rejeita H₀ (evidências de normalidade).

Se p < 0,05 → rejeita H₀ (não segue distribuição normal).

**c) Teste de Normalidade**

O **teste de Lilliefors** (uma adaptação do teste de Kolmogorov-Smirnov quando a média e variância são estimadas da amostra) foi aplicado às três variáveis quantitativas selecionadas:

- **valor_cte**
- **total_imposto**
- **volume*graneis_solidos***

**Hipóteses do teste**

- **H₀**: A variável segue uma distribuição normal.
- **H₁**: A variável não segue uma distribuição normal.

**Critério de decisão:**

- Se **p ≥ 0.05** → não rejeitamos H₀ (a variável pode ser considerada normal).
- Se **p < 0.05** → rejeitamos H₀ (a variável não segue distribuição normal).

---

### Estatísticas descritivas

| Variável                | Mínimo | Máximo  | Média    |
| ----------------------- | ------ | ------- | -------- |
| valor_cte               | 5.83   | 13390.0 | 5612.73  |
| total_imposto           | 0.0    | 2198.85 | 207.90   |
| volume*graneis_solidos* | 5000.0 | 74380.0 | 42072.30 |

---

## Resultados do Teste de Normalidade (Lilliefors)

| Variável                | p-valor | Conclusão                          |
| ----------------------- | ------- | ---------------------------------- |
| valor_cte               | 0.001   | Não segue normalidade (rejeita H₀) |
| total_imposto           | 0.001   | Não segue normalidade (rejeita H₀) |
| volume*graneis_solidos* | 0.001   | Não segue normalidade (rejeita H₀) |

**d) Histogramas e resultados dos testes estatísticos de normalidade**

<div align="center"><sub>Figura 14: Analise de Histogramas de variáveis</sub></div>

![Analise de Histogramas de variaveis](https://res.cloudinary.com/dt8qannja/image/upload/v1756405734/WhatsApp_Image_2025-08-28_at_15.27.21_g83tji.jpg)
<div align="center"><sup>Fonte: Grupo EtaNóis, autoral (2025)</sup></div>

Os três gráficos de histograma (valor_cte, total_imposto e volume_graneis_solidos) mostraram distribuições assimétricas em torno da média. Isso ficou evidente também na comparação entre as média e mediana, que apresentaram diferenças relevantes em todas as variáveis:
valor_cte: assimetria positiva (média > mediana), indicando presença de valores altos que puxam a média.

total_imposto: mediana = 0, o que mostra concentração em valores muito baixos ou nulos, com alguns poucos valores altos puxando a média.

volume_graneis_solidos: diferença entre média e mediana, também sugerindo assimetria.

Por isso, os dados não seguem uma distribuição normal. Realizamos o QQ-plot (Quantile-Quantile plot) que serve justamente para confirmar visualmente se as variáveis seguem ou não a distribuição normal. Ele compara os quantis observados dos dados com os quantis teóricos da normal.


**e) Comparação entre a média com a mediana de cada variável e resultados dos testes estatísticos de normalidade**


Comparação média vs mediana:
valor_cte: Média = 5612.73, Mediana = 5208.86
Diferença relevante entre média e mediana → sugere assimetria, possível desvio da normalidade.

total_imposto: Média = 207.90, Mediana = 0.00
Diferença relevante entre média e mediana → sugere assimetria, possível desvio da normalidade.

volume*graneis_solidos*: Média = 42072.30, Mediana = 46800.00
Diferença relevante entre média e mediana → sugere assimetria, possível desvio da normalidade

A comparação entre média e mediana reforça os resultados dos testes de normalidade: como as diferenças entre essas medidas são relevantes em todas as variáveis, conclui-se que as distribuições apresentam assimetria e não seguem uma distribuição normal.

### Escalonamento (Padronização ou normalização) nas variáveis quantitativas.

**a) Tipo de escalonamento será utilizado para cada uma das três variáveis? Justifique sua resposta**

Como os dados não seguem distribuição normal, o mais adequado é utilizar normalização (Min-Max Scaling) em vez de padronização (Z-score). Transformando os dados para um intervalo fixo (ex.: [0,1]) sem assumir normalidade:

Dado que os testes estatísticos (Lilliefors) mostraram que nenhuma das variáveis analisadas segue distribuição normal (p-valor < 0,05), a escolha mais apropriada é normalização (Min-Max Scaling), pois não pressupõe normalidade dos dados e garante que todas as variáveis fiquem comparáveis em mesma escala

**b) Dados estatísticos para cálculos de escalonamento referentes ao conjunto de dados completo**

#valor_cte
Mínimo: 5.83
Máximo: 13390.00
Média: 5612.73
Desvio Padrão: 2126.56

total_imposto
Mínimo: 0.00
Máximo: 2198.85
Média: 207.90
Desvio Padrão: 363.45

#volume*graneis_solidos*
Mínimo: 5000.00
Máximo: 74380.00
Média: 42072.30
Desvio Padrão: 8529.65

**c) Equação das variáveis**

**valor_cte,valor_cte_norm** = (x - 5.83) / (13390.00 - 5.83)

**total_imposto,total_imposto_norm** = (x - 0.00) / (2198.85 - 0.00)

**volume*graneis_solidos*,volume_graneis_solidos\_\_norm** = (x - 5000.00) / (74380.00 - 5000.00)

**d) Histogramas para as três variáveis**

<div align="center"><sub>Figura 15: Histogramas de variáveis numéricas antes da normalização</sub></div>

![Histogramas das variáveis numéricas antes da normalização](https://res.cloudinary.com/dt8qannja/image/upload/v1756405734/WhatsApp_Image_2025-08-28_at_15.27.21_g83tji.jpg)
<div align="center"><sup>Fonte: Grupo EtaNóis, autoral (2025)</sup></div>


<div align="center"><sub>Figura 16: Histogramas de variáveis numéricas após normalização</sub></div>

![Histogramas das variáveis numéricas após normalização](https://res.cloudinary.com/dszkyp8dh/image/upload/v1756412172/histogramas_normalizados_ycc6x2.png)
<div align="center"><sup>Fonte: Grupo EtaNóis, autoral (2025)</sup></div>

- **Comparação:**
  Os histogramas antes da normalização mostram os dados nas escalas originais. Após o MinMaxScaler, todos os valores ficam entre 0 e 1, mas o formato da distribuição permanece igual. Assim, a normalização altera apenas a escala, não o formato dos dados.

**e) 10 primeiros registros das variáveis quantitativas antes e depois da normalização.**

- Dados originais (primeiros 10 registros)

|     | valor_cte | total_imposto | volume*graneis_solidos* |
| --- | --------- | ------------- | ----------------------- |
| 0   | 3430.79   | 0.0           | 36560.0                 |
| 1   | 4267.84   | 0.0           | 45480.0                 |
| 2   | 3353.84   | 0.0           | 35740.0                 |
| 3   | 3402.64   | 0.0           | 36260.0                 |
| 4   | 3397.01   | 0.0           | 36200.0                 |
| 5   | 3355.72   | 0.0           | 35760.0                 |
| 6   | 4292.24   | 0.0           | 45740.0                 |
| 7   | 3410.15   | 0.0           | 36340.0                 |
| 8   | 3427.04   | 0.0           | 36520.0                 |
| 9   | 3428.91   | 0.0           | 36540.0                 |

---

- Dados normalizados (primeiros 10 registros)

|   | valor_cte | total_imposto | volume_graneis_solidos_ |
|---|-----------|---------------|--------------------------|
| 0 | 0.255896  | 0.0           | 0.454886                |
| 1 | 0.318437  | 0.0           | 0.583453                |
| 2 | 0.250147  | 0.0           | 0.443067                |
| 3 | 0.253793  | 0.0           | 0.450562                |
| 4 | 0.253372  | 0.0           | 0.449697                |
| 5 | 0.250287  | 0.0           | 0.443355                |
| 6 | 0.320260  | 0.0           | 0.587201                |
| 7 | 0.254354  | 0.0           | 0.451715                |
| 8 | 0.255616  | 0.0           | 0.454310                |
| 9 | 0.255756  | 0.0           | 0.454598                |

Dessa forma, a análise permitiu compreender o comportamento das variáveis, evidenciar a ausência de normalidade e aplicar o escalonamento adequado, garantindo maior consistência e preparação dos dados para as próximas etapas do projeto.