⚡ Calculadora de Consumo Elétrico Inteligente ⚡

Este projeto em Python ajuda usuários a estimar quanto um aparelho gasta de energia elétrica por mês.  
O sistema solicita informações como o tipo de aparelho, sua potência em watts e o tempo médio de uso diário.  
A partir desses dados, calcula o consumo mensal em **kWh/mês** e também estima o custo, considerando um valor fixo de **R$ 0,75 por kWh**.

🐍 Linguagem utilizaada

Python

📐Fórmula utilizada para o cálculo

(potencia * horasDia * 30) / 1000

Multiplicamos a potência do aparelho (em watts) pelo número de horas de uso diário e pelos 30 dias do mês. O resultado é dividido por 1000 para converter de Wh para kWh.

▶️ Como executar o programa

1º Certifique-se de ter o Python instalado no computador.  
2º Baixe ou clone este repositório.  
3º Abra o terminal na pasta do projeto.  
4º Execute o comando: python app.py

O programa será iniciado no terminal.

💡 Como utilizar

Informe os dados solicitados pelo sistema:

- Qual o tipo de aparelho? (Ex: Ventilador)  
- Qual a potência do aparelho em watts (W)? (Ex: 60)  
- Qual o tempo médio de uso diário em horas? (Ex: 12)

Após inserir as informações, o sistema exibirá o consumo mensal estimado em kWh e o custo aproximado em reais.

- Aparelho: Ventilador  
- Consumo estimado: 21.60 kWh/mês  
- Custo estimado: R$ 16.20 

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![GitHub](https://img.shields.io/badge/GitHub-Repositório-black?logo=github)
![Energia](https://img.shields.io/badge/Energia-Consumo-yellow?logo=lightning)
![Tecnologia](https://img.shields.io/badge/Tecnologia-Iniciação-green?logo=code)