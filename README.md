# Mancha Criminal: Análise de Dados de Segurança Pública na Baixada Fluminense

![Python](https://img.shields.io/badge/Python-3.14-blue)
![Pandas](https://img.shields.io/badge/Pandas-Data_Manipulation-150458)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Data_Visualization-red)

## Contexto Analítico
A percepção da violência urbana costuma ser distorcida por narrativas superficiais ou pelo volume absoluto de ocorrências. O propósito deste repositório é tratar a segurança pública de Duque de Caxias e da Baixada Fluminense estritamente como um problema analítico. 

Aplicando técnicas de Engenharia de Dados (ETL) e Ciência de Dados, este estudo processa bases históricas do estado para mapear a geografia do crime, testar hipóteses sobre a infraestrutura dos bairros e revelar a verdadeira proporção da violência letal na região.

## Questões de Pesquisa
1. Qual é a correlação entre a infraestrutura urbana de Duque de Caxias (centros comerciais vs. rodovias) e a tipologia dos roubos registrados?
2. Como a aplicação de métricas demográficas (taxa por 100 mil habitantes) altera o ranking histórico de letalidade entre os municípios da Baixada Fluminense?

## Metodologia e Fontes de Dados
A modelagem foi construída sobre dados primários e enriquecida com conhecimento de domínio:

* **ISP-RJ e SINESP:** Bases históricas oficiais contendo registros de crimes contra o patrimônio e contra a vida, segmentadas por Circunscrição Integrada de Segurança Pública (CISP).
* **IBGE (Censo 2022):** Integração de dados demográficos para normalização estatística.
* **Fundamentação Qualitativa:** Para garantir o rigor da análise, o estudo utiliza como base o relatório "Avaliação do Trabalho Policial nos Registros de Ocorrência". Este documento detalha o processo de formulação dos Registros de Ocorrência (R.O.s) nas Delegacias Legais do Rio de Janeiro. A compreensão de como a Polícia Civil tipifica e registra os homicídios na ponta da linha é crucial para identificar possíveis subnotificações e vieses na base de dados bruta.

## Arquitetura Técnica
O pipeline de dados foi desenvolvido 100% em Python, priorizando eficiência e reprodutibilidade:
* **Pandas:** Responsável pelo processo de extração, limpeza e enriquecimento (criação de features condicionais) das bases CSV de múltiplos gigabytes.
* **SQLite:** Utilizado como motor de banco de dados relacional local para garantir a integridade das agregações e consultas SQL nativas (`GROUP BY`, `ORDER BY`, agregações matemáticas).
* **Matplotlib:** Renderização gráfica dos outputs gerados pelas queries.

## Descobertas e Inteligência Extraída

### A Geografia do Roubo em Duque de Caxias
A análise regionalizada (por delegacia) comprovou que o perfil do crime acompanha o desenho urbano:
* **CISP 59 (Centro/Vila São Luiz):** Região caracterizada pelo alto fluxo de transporte e comércio. O volume histórico de roubos a pedestres chega a ser o dobro do roubo de veículos.
* **CISP 60 (Campos Elíseos/Saracuruna):** O comportamento se inverte. Cortada pela Rodovia Washington Luís (BR-040), a área apresenta uma predominância aguda de roubos de veículos, indicando uma preferência por alvos que garantam mobilidade e rotas de fuga rápidas.

### O Paradigma da Violência na Baixada
O cruzamento dos números absolutos de homicídios dolosos com o censo demográfico revelou uma falha comum na leitura direta de dados de segurança:
* **A Ilusão Absoluta:** Historicamente, Nova Iguaçu e Duque de Caxias lideram o ranking de mortes da região. Um olhar leigo apontaria ambas como as mais perigosas.
* **O Risco Relativo:** Ao calcular a taxa por 100.000 habitantes, o cenário muda. Embora Caxias possua um número absoluto vastamente maior que Belford Roxo, a taxa proporcional demonstra que Belford Roxo (356.04) possui um índice de letalidade superior ao de Duque de Caxias (350.67). Nova Iguaçu permanece como o epicentro estatístico (467.27).

## Estrutura do Código
* `01_criar_banco.py`: Setup estrutural do banco relacional.
* `04_importar_isp.py`: Script de ETL, transferindo a carga limpa do Pandas para o SQLite.
* `05_analise_roubos.py`: Queries de agregação focadas em crimes patrimoniais.
* `06_grafico_mancha.py`: Geração do mapa visual de roubos.
* `09_batalha_baixada.py`: Agrupamento absoluto de crimes contra a vida no SINESP.
* `10_taxa_100mil.py`: Algoritmo de normalização demográfica e descoberta de risco relativo.
* `/img`: Diretório de armazenamento das plotagens em alta resolução.

---
**Desenvolvido por Tiago Motta** *Projeto de portfólio com foco em análise de dados governamentais.*
---
📊 **Acompanhe as análises em tempo real:** Siga o projeto no Instagram: [@analisededadosd.caxias](https://www.instagram.com/analisededadosd.caxias?igsh=MXdxa3N0dnMxazNjYQ==)