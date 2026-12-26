# Montagem e fiação

![Por baixo](../ilustracoes/por-baixo.png)

## Ligações

**Sensor GY-521 → ESP32**

| Sensor | ESP32 |
|---|---|
| VCC | 3V3 |
| GND | GND |
| SDA | GPIO21 |
| SCL | GPIO22 |

**Motores** (vistos de cima, com a frente para longe de você)

| Posição | Giro | Fios do motor | GPIO |
|---|---|---|---|
| Frente esquerda | horário | azul e vermelho | 15 |
| Frente direita | anti-horário | preto e branco | 14 |
| Trás esquerda | anti-horário | preto e branco | 12 |
| Trás direita | horário | azul e vermelho | 13 |

**Cada motor tem um transistor**, porque o ESP32 não aguenta a corrente:

```
bateria + ───┬──── motor ────┬──── dreno do AO3400
             └── |◄ diodo ───┘
GPIO ────────┬──────────────────── porta (gate)
           10 kΩ
bateria − ───┴──────────────────── fonte (source)
```

A faixa do diodo fica do lado do **+**. O resistor de 10 kΩ mantém o motor parado enquanto o ESP32 liga. No AO3400, com
os dois pinos virados para você e o texto para cima, a porta é o da esquerda, a fonte o da direita e o dreno o de cima.
Confirme na folha de dados do que você comprou.

**Alimentação:** bateria + no pino VCC (5V) do ESP32 e − no GND. Os fios da bateria para os motores são os mais grossos e curtos.

## Ordem

1. Solde sensor e ESP32 **sem** os pinos de metal. Teste os dois pelo USB ([`04`](04-programa-e-voo.md)) antes de continuar.
2. Solde os 4 conjuntos de transistor, diodo e resistor. Isole com termorretrátil ou fita.
3. Empurre os motores nos tubos por cima, até o fundo. Os fios saem pelo rasgo.
4. Cole o sensor no centro com fita dupla de espuma, reto e nivelado. A espuma reduz a vibração.
5. Cole o ESP32 sobre a ponte e encaixe os 4 pinos no corpo; pingue cola quente se ficar solto.
6. Bateria embaixo, presa por elásticos nos rasgos. **O drone deve equilibrar no centro**, apoiado em dois dedos.
7. Meça com o multímetro se não há curto entre + e − antes de ligar a bateria.

**Nunca ligue o USB e a bateria ao mesmo tempo.**
