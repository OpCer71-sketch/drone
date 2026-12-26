# Impressão 3D

Todas as peças cabem numa mesa de **120 × 120 mm**, com até 91 mm de altura. A Bambu A1 mini, por exemplo, tem
[180 × 180 mm](https://bambulab.com/hu/a1-mini/tech-specs). Os braços são tubos de carbono: braço todo impresso
ficaria pesado e vibraria mais.

| Arquivo em [`impressao/`](../impressao) | Quantidade | Mesa × altura (mm) | Peso cada | Material |
|---|---|---|---|---|
| `0-gabarito` | 1, **antes de tudo** | 62 × 18 × 10 | 6 g | PETG |
| `1-placa-inferior` | 1 | 117 × 117 × 9 | 57 g | PETG |
| `2-placa-superior` | 1 | 117 × 117 × 9 | 57 g | PETG |
| `3-suporte-motor` | 4, mais 2 de reserva | 60 × 32 × 65 | 23 g | PETG |
| `4-bandeja-bateria` | 1 | 76 × 110 × 4 | 27 g | PETG |
| `5-suporte-camera` | 1 | 25 × 54 × 78 | 25 g | TPU; ou PETG |
| `6-suporte-fpv` | 1 | 78 × 27 × 28 | 8 g | PETG |
| `7-mastro-gps` | 1 | 78 × 76 × 91 | 27 g | PETG |

Total no drone: ~290 g. O peso é calculado; o fatiador dá o valor real e o tempo.

## Configuração

- **PETG**, camada de 0,2 mm, **5 paredes**, 5 camadas em cima e embaixo, preenchimento giroide de 40%.
- Não use PLA nas peças do corpo: amolece dentro de carro ou no sol.
- Os STL já estão na posição certa. Suporte só no `7-mastro-gps`, apoiado na mesa, e no `3-suporte-motor`, se a
  impressora não fizer bem o teto do furo do tubo. Limpe bem o furo depois.
- Peça para olhar se as camadas dos suportes de motor estão bem coladas. É a peça mais exigida.

## Comece pelo gabarito

Ele tem três canais, com folga de 0,2, 0,3 e 0,4 mm, e três furos, de 3,1, 3,2 e 3,3 mm. O tubo de 10 mm deve entrar
justo, com a mão. O projeto usa **0,3 mm**. Se o melhor for outro, mude `TUBO` em `ferramentas/pecas.py` e gere de novo.
Meça também o tubo: alguns vêm com 9,9 ou 10,1 mm.

## Mensagem para o vizinho

> Oi! Estou montando um drone e queria imprimir umas peças com você. São 10 peças em PETG, cerca de 300 g no
> total. A maior tem 117 × 117 × 9 mm e a mais alta tem 91 mm. Três perguntas: qual é a sua impressora e o tamanho da mesa? Você imprime PETG?
> Quanto cobra? Antes de tudo queria imprimir uma pecinha de teste de 6 g, para conferir o encaixe.

Quer mudar algo? Os arquivos `.step` abrem no FreeCAD ou no Fusion. `ferramentas/pecas.py` refaz tudo a partir das medidas.
