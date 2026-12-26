# Programa e primeiro voo

Conferido no Flix de 8/12/2026 (versão `b4ccba2`). Guia oficial, em inglês: [Usage](https://github.com/okalachev/flix/blob/master/docs/usage.md).

## Gravar o programa

1. Baixe [`flix.esp32.merged.bin`](https://quadcopter.dev/flix.esp32.merged.bin).
2. Ligue o ESP32 no USB e abra o [ESP32 Web Flasher](https://www.espboards.dev/tools/program/) no Chrome.
3. Aba *Flash*, escolha o arquivo, endereço **0**, e *Program*.
4. No celular ou notebook, conecte na rede Wi-Fi `flix`, senha `flixwifi`.
5. Abra o [QGroundControl](https://docs.qgroundcontrol.com/master/en/qgc-user-guide/getting_started/download_and_install.html). Ele conecta sozinho.

## Configurar

Em *Vehicle Setup → Parameters*:

| Parâmetro | Valor | Para quê |
|---|---|---|
| `IMU_MODEL` | 3 | Sensor MPU-6050 |
| `CTL_ATT_MAX` | 0,26 | Inclina no máximo 15°, mais fácil no celular |

Reinicie. Em *Analyze Tools → MAVLink Console*:

- `imu`: deve mostrar `status: OK` e `rate` perto de 1000.
- `ca`: calibra. Siga as 6 posições que ele pede.
- `ap meudrone umasenha123`: troca o nome e a senha da rede. **Faça isso**: a senha original é pública.

Incline o drone na mão: o horizonte na tela tem de acompanhar **para o mesmo lado**. Se não acompanhar, ajuste `IMU_ROT_YAW`
pela [tabela do guia](https://github.com/okalachev/flix/blob/master/docs/usage.md#define-imu-orientation). **Não voe com isso errado: ele capota na hora.**

## Motores, sem hélices e com a bateria

Comandos `mfl`, `mfr`, `mrl` e `mrr`: cada um gira um motor por 3 segundos (frente/trás, esquerda/direita). Confira posição e
sentido com a tabela de [`03`](03-montagem.md). Girou ao contrário: inverta os dois fios do motor.

## Controle no celular

No QGroundControl, ligue *Virtual Joystick* e **desligue** *Auto-Center Throttle*. Alternativa mais simples no Android:
[Mavlink Joystick](https://github.com/goldarte/mavlink-joystick/releases/latest).

- **Ligar os motores:** alavanca esquerda para baixo e para a direita.
- **Desligar:** alavanca esquerda para baixo e para a esquerda. **Treine este até sair sem pensar.**

## Testes, nesta ordem

- [ ] Sem hélices: ligar, desligar e mexer as alavancas.
- [ ] Sem hélices: motores ligados, desligue o Wi-Fi do celular. Depois de 1 segundo os motores devem perder força e parar.
- [ ] Hélices no lugar. O ar tem de ir para baixo.
- [ ] Saltos de 10 cm sobre tapete, em sala vazia, com óculos de proteção.
- [ ] Parado a 50 cm por 10 segundos. Ele escorrega para os lados: corrigir é com você.
- [ ] Pouse aos **4 minutos**. Descarregar demais estraga a bateria.

## Segurança

- **Perdeu o sinal:** ele nivela e reduz a força. Na prática cai em cerca de 2 segundos. Voe baixo, até 2 m, e longe de gente.
- Bateria: carregue sobre piso frio, com alguém por perto. Estufou ou furou, não use mais.
- Voe dentro de casa ou sem vento. Ao ar livre, consulte antes as regras da ANAC e o SARPAS do DECEA, mesmo com drone leve.
