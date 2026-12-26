# Câmera, a segunda etapa

![Com câmera](../ilustracoes/com-camera.png)

**Só depois de voar bem.** Com a câmera, o peso vai de 71 para ~83 g e a força cai de 1,7 para 1,45 vez o peso. Ele voa,
mas mais lento para reagir e por menos tempo: planeje 3 a 4 minutos.

| Item | Preço |
|---|---|
| [ESP32-CAM com câmera OV2640](https://lista.mercadolivre.com.br/esp-cam) | R$ 120 |
| Conversor pequeno para 5 V, de 500 mA ou mais | R$ 10* |
| Suporte impresso (`3-suporte-camera`) | ~R$ 2* |

1. Grave na ESP32-CAM o exemplo *CameraWebServer* do Arduino, configurado para **criar a própria rede Wi-Fi**.
2. Alimente pelos 5 V do conversor, ligado à bateria do drone. Os terras ficam juntos.
3. Encaixe o suporte nos dois rasgos da frente e cole a placa com fita dupla.
4. Use 320 × 240 ou 640 × 480.

**O celular só entra em uma rede por vez.** O mais simples é pilotar com um aparelho e ver a imagem em outro. São
redes separadas de propósito: se o vídeo travar, o controle do drone não depende dele. As duas usam 2,4 GHz e ainda podem
se atrapalhar; escolha canais afastados, como 1 e 11, e teste no chão.

A imagem é simples e chega atrasada. Serve para espiar e fotografar, **não para pilotar por ela**.
