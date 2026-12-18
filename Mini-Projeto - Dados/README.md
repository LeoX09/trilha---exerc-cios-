# Titanic — Meu primeiro teste no Kaggle

No começo do projeto, fiquei com uma dúvida. Se a coluna `Survived` já diz quem sobreviveu, como eu sei que o modelo aprendeu alguma coisa?

Foi quando separei os dados que isso fez sentido pra mim. Usei 712 passageiros para treinar o modelo e deixei outros 179 para testar. Na hora de prever, a árvore só recebia a idade, o sexo, a classe e o valor da passagem. Depois eu comparava as previsões com o que realmente aconteceu.

## O que eu testei

Comecei com um modelo que sempre dava a mesma resposta, que o passageiro não sobreviveu. Só com isso ele já acertava 61,5% dos casos. A árvore de decisão com profundidade 3 chegou a 79,3%. Na prática, foram 32 acertos a mais.

Quando olhei a matriz de confusão, vi que a árvore errou a previsão de 24 dos 69 passageiros que sobreviveram. Foi aí que entendi por que vale a pena olhar quais erros o modelo comete, mesmo quando a porcentagem de acertos parece boa.

Também testei algumas mudanças pra ver se conseguia melhorar o resultado.

- Incluí o porto de embarque e a quantidade de familiares a bordo. A árvore continuou com os mesmos 79,3% de acerto.
- Aumentei a profundidade da árvore. Sem limite, ela acertou 98,2% no treino e 79,9% no teste. Foi assim que vi o *overfitting* na prática.
- Comparei a árvore com KNN, regressão logística e Random Forest. O Random Forest ficou um pouco à frente, com 80,4% no teste local.

Pra escolher a profundidade da árvore, usei validação cruzada. As profundidades 4 e 6 ficaram com média de 82,3% nas cinco rodadas. Assim, consegui comparar as opções usando só os dados de treino.

## E se o modelo já soubesse a resposta?

Em um dos desafios, coloquei uma cópia de `Survived` entre as informações que o modelo recebia, com o nome de `alive`. Ele acertou 100%. Acabei voltando à minha dúvida do começo. Dessa vez, a resposta estava mesmo ali. Aprendi que isso se chama **vazamento de dados**.

Também fiz o caminho inverso com o KMeans. Agrupei os passageiros por idade, sexo e classe sem usar a informação de sobrevivência. Só depois fui conferir quantas pessoas sobreviveram em cada grupo. A diferença foi grande, de 17% em um grupo a 95% em outro.

## Resultado no Kaggle

Para o envio, usei a árvore de profundidade 3. Treinei com todos os passageiros do arquivo de treino e gerei o `submission.csv` com 418 previsões. Meu score foi **0,77990 (77,99%)**.

![Minha submissão na competição Titanic do Kaggle com score de 0,77990](assets/kaggle.png)

O próximo teste que eu faria é enviar as previsões do Random Forest pra ver se a pequena vantagem que ele teve no meu teste também aparece no Kaggle.
