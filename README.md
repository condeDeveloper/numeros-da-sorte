# numeros-da-sorte

Os números da sorte de Ulam em Python 3.10+, sem dependência nenhuma. O crivo apaga
posições, e não múltiplos, e corre até 2 · 10^7. Um segundo crivo escrito pela
definição confere tudo até 100.000, e duas sequências da OEIS conferem os 200.000
primeiros números da sorte e os 10.000 primeiros que também são primos.

## O crivo

Comece com os ímpares: `1 3 5 7 9 11 13 15 17 19 21 ...`. O segundo número é 3: apague
todo terceiro número da lista (5, 11, 17, ...). Sobra `1 3 7 9 13 15 19 21 ...`, e o
próximo sobrevivente é 7: apague todo sétimo da lista que sobrou. Depois o 9, o 13, e
assim por diante. O que nunca é apagado é número da sorte: 1, 3, 7, 9, 13, 15, 21, 25,
31, 33...

A diferença para o crivo de Eratóstenes é que ele apaga **posições**. Não dá para riscar
uma tabela de 0 a N, porque a lista encolhe a cada passo e a posição de todo mundo
muda. Aqui a lista é um `array` de inteiros, e cada passo é um `del lista[k-1::k]`, que o
Python faz em C.

## Os quatro achados

- **Os números da sorte só empatam com os primos até o 16.** Contando quantos há até x,
  os números da sorte alcançam ou passam os primos em 8 valores de x, o último em 16.
  Depois ficam sempre atrás, e a razão quase não se mexe: 0,9097 em 10^4, 0,9167 em
  10^7, 0,9169 em 2 · 10^7.
- **Todo par de 2 a 10^7 é soma de dois números da sorte.** É o Goldbach deles, e não
  falhou nenhuma vez. A menor parcela nunca passa de 1.101, que é a do 8.680.044.
- **Nenhum número da sorte deixa resto 2 na divisão por 3.** Dos 1.164.978 até 2 · 10^7,
  583.392 deixam resto 0, 581.586 deixam resto 1 e nenhum deixa resto 2. O primeiro
  passo explica: as posições 3, 6, 9... da lista de ímpares são 5, 11, 17..., exatamente
  os ímpares de resto 2.
- **Há quase tantos pares gêmeos de números da sorte quanto de primos.** Até 2 · 10^7
  são 101.451 pares da sorte que diferem de 2, contra 107.407 pares de primos gêmeos.
  113.747 números são da sorte e primos ao mesmo tempo, e a maior distância entre dois
  números da sorte vizinhos é 182, depois do 8.825.911.

## Os juízes

**O crivo pela definição.** `sorte_pela_definicao` refaz a lista do zero a cada passo,
guardando só quem não está numa posição múltipla de k. Não usa `del` com passo nem
`array`, e não tem o atalho de parar quando k passa do tamanho da lista: para no
primeiro passo que não apaga ninguém. Confere o crivo até 100.000.

**A OEIS.** Os b-files guardados como impressão digital (quantos termos, soma e hash
módulo 2^61 - 1):

| sequência | o que é | termos |
|---|---|---|
| A000959 | números da sorte | 200.000, até 3.022.281 |
| A031157 | da sorte e primos | 10.000, até 1.191.163 |

O crivo dos primos, usado nas comparações, é conferido por divisão até 20.000.

## Da sorte contra primos

| até | da sorte | primos | razão |
|---|---|---|---|
| 10 | 4 | 4 | 1,0000 |
| 100 | 23 | 25 | 0,9200 |
| 1.000 | 153 | 168 | 0,9107 |
| 10.000 | 1.118 | 1.229 | 0,9097 |
| 100.000 | 8.772 | 9.592 | 0,9145 |
| 1.000.000 | 71.918 | 78.498 | 0,9162 |
| 10.000.000 | 609.237 | 664.579 | 0,9167 |
| 20.000.000 | 1.164.978 | 1.270.607 | 0,9169 |

Último algarismo, até 2 · 10^7: 1 em 232.155, 3 em 235.161, 5 em 231.210, 7 em 234.602
e 9 em 231.850.

## Distâncias recorde entre vizinhos

Dez dos 19 recordes até 2 · 10^7:

| número | distância até o próximo |
|---|---|
| 1 | 2 |
| 15 | 6 |
| 171 | 18 |
| 1.057 | 30 |
| 23.205 | 64 |
| 97.113 | 100 |
| 636.291 | 144 |
| 1.661.215 | 158 |
| 6.100.953 | 162 |
| 8.825.911 | 182 |

## Goldbach da sorte

A menor parcela que resolve cada par, em seis dos recordes até 10^7:

| par | menor parcela |
|---|---|
| 53.426 | 367 |
| 442.932 | 699 |
| 2.274.288 | 819 |
| 5.566.124 | 883 |
| 6.994.082 | 997 |
| 8.680.044 | 1.101 |

## O que as medidas me corrigiram

- **Escrevi as impressões digitais da OEIS de cabeça.** No primeiro rascunho do juiz, a
  soma e o hash de A000959 e A031157 eram números que eu digitei, não o que o b-file dá.
  Calculados do b-file, saíram outros: a soma de A000959 é 290.436.504.308, e eu tinha
  posto 291.876.659.349. A conferência teria acusado "não bate" contra um crivo certo.
- **Achei que 10^8 levaria um minuto.** Até 10^7 o crivo levou 1,6 s, e eu estiquei a
  conta. Medido: 2 · 10^7 levou 45,6 s e 4 · 10^7 levou 286,7 s, e 10^8 não terminou em
  12 minutos. Dobrar n custou mais de 28 vezes o tempo. O caso pesado ficou em
  2 · 10^7.

## Rodar

```bash
pip install -e ".[dev]"
pytest                             # a bateria rápida, uns 30 s
pytest -m pesado                   # até 2 · 10^7
python -m sorte                    # os números da sorte até 300
python -m sorte passos 60          # o crivo passo a passo
python -m sorte 1000000
python ferramentas/medidor.py --tudo
```

## Mapa

| arquivo | o que faz |
|---|---|
| `sorte/nucleo.py` | o crivo por posições, os primos, as contagens e o Goldbach |
| `sorte/juiz.py` | o crivo pela definição, divisão e as impressões da OEIS |
| `sorte/medidas.py` | contra os primos, gêmeos, restos, distâncias, Goldbach |
| `ferramentas/medidor.py` | imprime as tabelas deste README |
| `testes/test_medidas.py` | os números acima, presos |
| `testes/test_pesados.py` | até 2 · 10^7, uns 2 min |

18 testes. MIT.
