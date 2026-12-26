# Montagem, fiação e configuração

**Regra número um: hélices só entram no campo.** Toda a bancada é feita sem elas.

## Estrutura

1. Corte 4 tubos de **111 mm** com serra fina, sob água ou com máscara: pó de carbono faz mal. Lixe as pontas.
2. Encaixe cada tubo no suporte do motor, até o fundo. Com o suporte apoiado na mesa, fure o tubo pelo furo lateral
   (3 mm), cole com epóxi e passe um M3 × 25 com porca.
3. Deite os tubos na placa inferior, com as pernas para baixo e os quatro motores no mesmo nível. A ponta de dentro fica a
   27 mm do centro. Ponha a placa superior e fure os tubos pelos furos a 45 mm do centro.
4. Ponha antes os 4 parafusos da pilha (M3 × 40), de baixo para cima, com a cabeça embutida. Monte sobre eles o ESC e a controladora, com as borrachas do kit.
5. Passe os M3 × 30 pelos furos dos tubos, de baixo para cima, e rosqueie neles os espaçadores de 35 mm.
6. Aperte os lados de cada tubo com M3 × 30 e porca autotravante. Os da frente prendem também os suportes das câmeras;
   os de trás, o mastro do GPS. Se algum ficar curto, use um mais longo, nunca menos rosca na porca.
7. Motores: M3 × 8, com trava-rosca. **O parafuso não pode encostar na bobina**: gire o motor com a mão e confira.
8. Bandeja sobre os espaçadores; bateria com duas cintas. **O drone tem de equilibrar no centro**, segurado por dois dedos.
   Mova a bateria até equilibrar.

## Fiação

```mermaid
flowchart LR
  BAT[Bateria 4S XT60] --> ESC[ESC 4 em 1 + capacitor]
  ESC --> M[4 motores]
  ESC -- cabo do kit --> FC[Controladora F405 V4]
  RX[Receptor ELRS] -- "TX no R2, RX no T2, 5 V" --> FC
  GPS[GPS] -- "TX no R6, RX no T6, 5 V" --> FC
  BUS[Bússola do GPS] -- "SDA, SCL" --> FC
  CAM[Câmera FPV] -- "vídeo no CAM, 5 V" --> FC
  FC -- "VTX: vídeo; T1: ajuste; 5 V" --> VTX[Transmissor de vídeo]
  BUZ[Buzina] --> FC
```

- **Nunca ligue o transmissor de vídeo sem antena**: ele queima. O TX800 aceita até 5,5 V; não use a saída de 9 V.
- Capacitor soldado nos terminais da bateria do ESC, com a polaridade certa.
- GPS no alto do mastro, com a seta para a frente, longe dos fios de força.
- Confira os nomes no desenho da sua placa e na [página do ArduPilot](https://ardupilot.org/copter/docs/common-speedybeef4-v3.html).
- Antes da primeira ligação, meça com o multímetro se há curto entre + e − do XT60. Ligue a primeira vez com um limitador
  de corrente ("smoke stopper").

## Programa

1. No computador, grave o [ArduCopter `speedybeef4v4`](https://firmware.ardupilot.org/Copter/stable/speedybeef4v4/).
   Na primeira vez use `arducopter_with_bl.hex`, com o botão BOOT apertado ao ligar o USB.
2. No Mission Planner, carregue [`ardupilot/drone.param`](../ardupilot/drone.param), reinicie e **carregue de novo**:
   alguns parâmetros só aparecem depois da primeira vez.
3. Calibre acelerômetro, bússola (ao ar livre) e rádio.
4. *Motor Test*, **sem hélices**. Confira a ordem e o giro, vistos de cima:

| | Esquerda | Direita |
|---|---|---|
| **Frente** | motor 4, horário | motor 2, anti-horário |
| **Trás** | motor 3, anti-horário | motor 1, horário |

   Motor ao contrário: inverta dois dos três fios dele.
5. Compare tensão e corrente mostradas com um multímetro ou com o carregador e ajuste `BATT_VOLT_MULT` e
   `BATT_AMP_PERVLT`. **Sem isso, o aviso de bateria baixa não é confiável.**

## Chaves do rádio

| Canal | Função |
|---|---|
| 5 | Armar e desarmar |
| 6 | Modo: **Loiter** (para no lugar), AltHold, **RTL** (volta sozinho) |
| 8 | Desliga os motores na hora. Só para emergência, porque o drone cai |

## Proteções já configuradas

- Rádio perdido: sobe a 40 m, volta e pousa. Bateria com 35% ou 14 V: volta. Com 15% ou 13,2 V: pousa onde estiver.
- Cerca de **60 m de altura e 300 m de distância**: ao passar, ele volta.
- O RTL vai em linha reta. Se houver algo com mais de 35 m por perto, aumente `RTL_ALT_M`, sem passar de 60 m.
