# Filmagem, 2 km e regras

## Pode voar a 2 km?

**O drone consegue; o voo recreativo comum não permite.** O limite recreativo do DECEA é de **300 m de distância e 60 m de
altura** ([ICA 100-40](https://www.gov.br/defesa/pt-br/assuntos/aerolevantamento/arquivos/2026/ica-100-40-publicada-port-2094-dnor8-18-03-2026-bca-058-30-03-2026.pdf)).
Vale também para drone comprado pronto. A 2 km você não enxerga o drone: isso é voo além da linha de visada, que
entra na categoria específica, com autorização da ANAC e do DECEA.

Por isso a cerca do drone vem em 300 m. O alcance de 2 km serve de margem: a 300 m o sinal sobra. Só mude
`FENCE_RADIUS` com a autorização na mão.

## Antes de voar

- **SISANT:** cadastro obrigatório, porque pesa mais de 250 g. Escreva o número no drone.
- **SARPAS:** peça acesso ao espaço aéreo antes de cada voo.
- **30 m** de quem não participa, e o drone sempre à vista. De óculos, tenha ao lado um observador que o enxergue.
- **Anatel:** rádio, receptor e transmissor de vídeo precisam de homologação. Há processo para uso próprio, inclusive para
  [drone montado em casa](https://www.meutim.live/blog/como-homologar-drones-de-fabricacao-caseira-ou-fpv-na-anatel).
  Confirme no manual a potência permitida em 5,8 GHz. Comece em 25 mW: não achei fonte oficial que libere os 800 mW.
- **Filmagem paga ou para uma empresa não é recreação:** aplica-se o
  [RBAC 100](https://pergamum.anac.gov.br/pergamum/vinculos/RBAC100EMD00.pdf), com outras exigências. Não filme pessoas nem
  casas de perto sem permissão.

As regras mudaram em 2026. Confirme na ANAC, no DECEA e na Anatel antes do primeiro voo.

## Como filmar bem

- Câmera em 4K a 30 ou 60 quadros, estabilização ligada e **campo "linear" ou estreito**. No campo largo, as
  hélices da frente aparecem nos cantos de cima.
- Calço de espuma sob a parte de trás da câmera, para apontar uns 10 a 15° para baixo.
- Sem suporte motorizado, o drone inclina e a imagem inclina junto. Voe devagar: até 5 m/s, com curvas largas.
- Loiter já limita a 10 m/s e o giro a 60°/s, para suavizar. Para mais suave, baixe `LOIT_SPEED_MS` e `PILOT_Y_RATE`.
- Imagem tremida ou "gelatina": troque hélices amassadas, balanceie e imprima o suporte da câmera em TPU.
- Quem filma é a câmera de ação. A câmera FPV só serve para enquadrar; não é imagem de qualidade.
