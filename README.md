## Classificador de NCM
O arquivo main.py contem uma simples tarefa de coletar do usuário informação sobre o produto final exemplo:

### "Escreva abaixo os materiais/insumo que compõe o produto final: "
### user input:
café torrado em grãos, embalagem 500g
### resposta da IA:
0901.21.00 — Café torrado, mesmo descafeinado, em grãos, acondicionado para venda a retalho.

## também foi adicionado a opção de rodar local pelo llama (modelo gemma4:26b). O arquivo que faz essa tarefa é o classlocal.py. veja o resultado abaixo:
### user input:
café torrado em grãos, embalagem 500g
### resposta da IA:
NCM: 0901.21.00
Justificativa: Café torrado, não descafeinado, apresentado em grãos.
