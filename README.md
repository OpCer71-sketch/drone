# Drone caseiro de 6 polegadas

Quadricóptero com corpo impresso em 3D, braços de carbono, GPS e volta automática. Leva uma câmera de ação e tem
sinal e bateria para ir a 2 km e voltar.

![Drone em voo, imagem de IA](ilustracoes/drone-ia.jpg)

*Imagem gerada por IA a partir do modelo 3D: o drone ainda não foi construído. As medidas valem nos desenhos:*

| Montagem | De cima | De lado |
|---|---|---|
| ![Montagem](ilustracoes/montagem.png) | ![De cima](ilustracoes/vista-superior.png) | ![De lado](ilustracoes/vista-lateral.png) |

> **Só quer filmar? Compre pronto.** Um DJI Mini 4K custa metade e filma melhor. A comparação está em
> [`docs/01`](docs/01-montar-ou-comprar.md).
>
> **Voo recreativo vai até 300 m de distância e 60 m de altura.** O drone vem limitado a isso. Voar a 2 km exige
> autorização: [`docs/05`](docs/05-filmagem-e-regras.md).
>
> **Calculado e testado no simulador, ainda não construído nem voado.**

| Característica | Valor |
|---|---|
| Tamanho | 300 mm entre motores opostos, hélices 6×3,5 |
| Peso | ~1,3 kg, com câmera de 125 g |
| Motores e bateria | 2306 2400 KV; LiPo 4S 5000 mAh |
| Força | 4,5 vezes o peso |
| Tempo parado no ar | ~11 min, com volta aos 35% da bateria (simulador) |
| Peças impressas | 10, ~290 g de PETG, em mesa de 120 × 120 mm ou maior |
| Custo | ~R$ 5.640 completo |

## Documentos

| Arquivo | Conteúdo |
|---|---|
| [`docs/01`](docs/01-montar-ou-comprar.md) | Montar ou comprar pronto |
| [`docs/02`](docs/02-lista-de-compras.md) | Lista de compras, com links e preços |
| [`docs/03`](docs/03-impressao-3d.md) | Impressão 3D e mensagem para quem vai imprimir |
| [`docs/04`](docs/04-montagem-e-configuracao.md) | Montagem, fiação e programa |
| [`docs/05`](docs/05-filmagem-e-regras.md) | Filmagem, 2 km e regras |
| [`docs/06`](docs/06-testes.md) | Testes no campo e resultados do simulador |
| [`impressao/`](impressao) | STL para imprimir e STEP para editar |
| [`ardupilot/drone.param`](ardupilot/drone.param) | Configuração inicial |

## Ferramentas

```
python3 ferramentas/calculos.py            # peso, equilíbrio, potência, autonomia
python ferramentas/pecas.py                # refaz STL e STEP          (cadquery, trimesh)
python ferramentas/montagem.py             # confere encaixes e refaz as vistas (cadquery)
python ferramentas/simular.py ./arducopter # voa no simulador          (pymavlink)
```

Motores, bateria e tubo são os mesmos do [avião VTOL](https://github.com/OpCer71-sketch/aeromodelo).
