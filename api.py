import fastapi
import json 
from decimal import Decimal
import urllib.request
url=("https://olinda.bcb.gov.br/olinda/servico/PTAX/versao/v1/odata/CotacaoDolarPeriodo(dataInicial=@dataInicial,dataFinalCotacao=@dataFinalCotacao)?@dataInicial='12-03-2026'&@dataFinalCotacao='12-10-2026'&$top=1&$orderby=dataHoraCotacao%20desc&$format=json&$select=cotacaoCompra,cotacaoVenda,dataHoraCotacao")

with urllib.request.urlopen(url, timeout=10 ) as resposta:
    dados =json.loads(resposta.read().decode("utf8"))

print(dados)

if dados.get("value"):
    item = dados["value"][0]
    conpra = Decimal(str(item["cotacaoCompra"]))
    venda = Decimal(str(item["cotacaoVenda"]))
print("\n compra:",conpra, "\n venda:", venda,"\ndat/hora:", item["dataHoraCotacao"])