# Inteli - Instituto de Tecnologia e Liderança

<p align="center">
<a href= "https://www.inteli.edu.br/"><img src="assets/inteli.png" alt="Inteli - Instituto de Tecnologia e Liderança" border="0"></a>
</p>

# Projeto: **Modelo Preditivo: TRACK VISION**


## Grupo EtaNóis

## Integrantes:

* <a href="https://www.linkedin.com/in/guilherme-hassenpflug-644ba4342/">Guilherme Hassenpflug</a>
* <a href="https://www.linkedin.com/in/leonardo-lameda/">Leonardo Nicoli Lameda</a>
* <a href="https://www.linkedin.com/in/livianegrini/">Lívia de Souza Negrini</a>
* <a href="https://www.linkedin.com/in/matheusferreiradasilva-/">Matheus Ferreira da Silva</a>
* <a href="https://www.linkedin.com/in/rafael-figueiredo-campos-72131735b/">Rafael Figueiredo Campos</a>
* <a href="https://www.linkedin.com/in/raianearaujobrandao/">Raiane Araujo Brandão</a>
* <a href="https://www.linkedin.com/in/sofia-arone/">Sofia Della Zuana Arone</a>

## Professores:


### Orientador(a)

<a href="https://www.linkedin.com/in/marcelo-gon%C3%A7alves-phd-a550652/">Marcelo Luiz do Amaral Gonçalves</a>

### Instrutores

- <a href="https://www.linkedin.com/in/anacristinadossantos/">Ana Cristina dos Santos</a>
- <a href="https://www.linkedin.com/in/bruna-mayer/">Bruna Mayer Costa</a>
- <a href="https://www.linkedin.com/in/bryan-kano/">Bryan Kano Ferreira</a>
- <a href="https://www.linkedin.com/in/diogo-martins-gon%C3%A7alves-de-morais-96404732/">Diogo Martins Gonçalves de Morais
</a>
- <a href="https://www.linkedin.com/in/henrique-mohallem-paiva-6854b460/">Henrique Mohallem Paiva</a>

## 📝 Descrição

O projeto Track Vision tem como objetivo desenvolver um modelo preditivo de custos de frete rodoviário inbound para a empresa Atvos, atuante no setor de bioenergia. O transporte rodoviário inbound, responsável pelo fornecimento de insumos como calcário e gesso para usinas e fazendas, representa um dos principais componentes de custo logístico da empresa. Entretanto, esse processo é fortemente impactado por variações sazonais de preços, influenciadas por fatores como safra agrícola, demanda por caminhões, concorrência com outros setores logísticos e variações no preço do combustível.

Diante desse cenário, a solução proposta utiliza modelos de aprendizado de máquina para prever o valor unitário do frete (R$/tonelada) para horizontes de 6 a 12 meses, com base em dados históricos e variáveis climáticas, sazonais e regionais. A metodologia adotada segue o framework CRISP-DM, abrangendo desde a compreensão do negócio e dos dados até a modelagem, avaliação e implantação dos modelos. Foram testados e comparados diferentes algoritmos, como LightGBM, Random Forest e XGBoost, para selecionar a solução mais robusta e precisa para o problema.

Como resultado dessa comparação, o modelo final escolhido foi o XGBoost, devido à sua excelente performance em dados tabulares e capacidade de capturar padrões complexos de forma eficiente. A partir diso, a Atvos poderá antecipar variações de preço, negociar contratos de forma mais estratégica e otimizar seus estoques logísticos. Além de reduzir custos, o modelo oferece previsibilidade operacional, de modo a fortalecer a capacidade da empresa de planejar com eficiência em um mercado altamente competitivo e sazonal.

<b>Link para vídeo demonstrativo:</b> <a href="https://youtu.be/peDHNuJLI48">TRACK VISION DEMO VIDEO</a>

Caso tenha publicado seu modelo preditivo em uma aplicação web, não deixe de colocar o link de acesso aqui.

## 📁 Estrutura de pastas

Dentre os arquivos presentes na raiz do projeto, definem-se:

- <b>readme.md</b>: arquivo que serve como guia e explicação geral sobre o projeto (o mesmo que você está lendo agora).

- <b>assets</b>: todas as imagens e mídias utilizadas nos notebooks e documentação são posicionadas aqui.

- <b>documents</b>: aqui estarão todos os documentos do projeto.

- <b>notebooks</b>: todos os Jupyter Notebooks criados para desenvolvimento do projeto.

#### Estrutura detalhada:
```
.
├── assets
│   ├── .DS_Store
│   └── inteli.png
├── documentos
│   └── documentacao.md
├── notebooks
│   ├── modelo_frete_xgb.joblib
│   └── notebook.ipynb
├── src
│   └── app.py
├── .gitignore
└── README.md
```

## 💻 Execução dos projetos

Este projeto pode ser executado localmente (VS Code + Python) ou diretamente no Google Colab, sem necessidade de instalação local.

> **Importante:** Certifique-se de que as bases de dados fornecidas estejam em `assets/database/`.  
> Ex.: `assets/database/base_cte_22_24.csv`, `assets/database/base_cte_24_25.csv`, `assets/database/base_numerical.csv`, etc.

### Execução Local (VS Code + Python)

Requisitos: 
- Python 3.9+
- VS Code com a extensão Python
- Pip atualizado (pip install --upgrade pip)
- Bibliotecas: pandas, numpy, scikit-learn, xgboost, matplotlib, seaborn

#### Instalação de Dependências

Na pasta do projeto, execute no terminal:

```pip install pandas numpy scikit-learn xgboost matplotlib seaborn```

#### Execução

1. Abra a pasta do projeto no VS Code.
2. Selecione e abra o notebook .ipynb desejado.
3. Escolha o kernel Python adequado no canto superior direito.
4. Execute célula por célula ou todo o notebook de uma vez.

---

### Execução do Front-end (Streamlit)

O front-end da aplicação foi desenvolvido utilizando **Streamlit** e pode ser acessado localmente pelo navegador.

1. No diretório raiz do projeto, abra o terminal.
2. Navegue até a pasta `src`:
```
   cd src
```
Execute o aplicativo Streamlit:
```
    streamlit run app.py
```

O Streamlit abrirá automaticamente uma nova aba no navegador (geralmente em http://localhost:8501), exibindo a interface do projeto Track Vision.

### Execução no Google Colab

1. Acesse ou faça upload do notebook no Google Colab.

2. Vá em Arquivo → Salvar uma cópia no Drive para garantir que as alterações sejam salvas.
 - > ⚠️ Se você não salvar uma cópia no seu Drive, as alterações serão perdidas ao fechar a aba.
 
3. Instale as dependências necessárias no início do notebook (se solicitado):
```!pip install pandas numpy scikit-learn xgboost matplotlib seaborn```

4. Execute as células normalmente.

## 🗃 Histórico de lançamentos

* **1.0.0**
    **09/10/2025: Sprint 5**
    - Modelo Final
    - Front-end da Aplicação
* **0.4.0**
    **29/09/2025: Sprint 4**
    - Comparação de modelos
* **0.3.0**
    **12/09/2025: Sprint 3**
    - Preparação dos Dados e Modelagem
* **0.2.0**
    **29/08/2025: Sprint 2**
    - Exploração de Dados, Pré-processamento e Levantamento de Hipóteses
    - Jornadas de Usuário
    - Distribuição normal e teste de hipótese
* **0.1.0**
    **15/08/2025: Sprint 1**
    - Entendimento do negócio
    - Políticas de Privacidade
    - Personas

## 📋 Licença/License

<p xmlns:cc="http://creativecommons.org/ns#" xmlns:dct="http://purl.org/dc/terms/">
  <img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/cc.svg?ref=chooser-v1">
  <img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/by.svg?ref=chooser-v1">
  <a property="dct:title" rel="cc:attributionURL" href="https://github.com/Inteli-College/2025-2A-T19-IN03-G03">Track Vision</a> by 
  <a rel="cc:attributionURL dct:creator" property="cc:attributionName" href="https://www.yggbrasil.com.br/vr">Inteli</a>, 
  <a href="https://www.linkedin.com/in/guilherme-hassenpflug-644ba4342/">Guilherme Hassenpflug</a>, 
  <a href="https://www.linkedin.com/in/leonardo-lameda/">Leonardo Nicoli Lameda</a>, 
  <a href="https://www.linkedin.com/in/livianegrini/">Lívia de Souza Negrini</a>, 
  <a href="https://www.linkedin.com/in/matheusferreiradasilva-/">Matheus Ferreira da Silva</a>, 
  <a href="https://www.linkedin.com/in/rafael-figueiredo-campos-72131735b/">Rafael Figueiredo Campos</a>, 
  <a href="https://www.linkedin.com/in/raianearaujobrandao/">Raiane Araujo Brandão</a>, 
  <a href="https://www.linkedin.com/in/sofia-arone/">Sofia Della Zuana Arone</a> 
  is licensed under 
  <a href="http://creativecommons.org/licenses/by/4.0/?ref=chooser-v1" target="_blank" rel="license noopener noreferrer" style="display:inline-block;">
    Attribution 4.0 International
  </a>.
</p>
