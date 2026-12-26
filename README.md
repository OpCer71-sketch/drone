# Minidrone para aprender gastando pouco

Drone de 12 cm entre motores, com corpo impresso em 3D, cérebro ESP32 e **controle pelo celular**, por uma rede
Wi-Fi que ele mesmo cria. Usa o programa aberto [Flix](https://github.com/okalachev/flix), que já voa em drones montados
por outras pessoas com estas mesmas peças.

![Montagem](ilustracoes/montagem.png)

| | |
|---|---|
| Custo | **~R$ 395**, sem frete nem ferramentas |
| Peso | ~71 g |
| Tempo de voo | ~5 min (a conta dá até 8, em condição ideal) |
| Alcance | 20 a 50 m, estimado |
| Câmera | Opcional, depois que voar bem |

> **Vale mais que um drone de R$ 200 da Shopee? Para voar e brincar, não.** O pronto custa a metade e já vem com
> câmera e controle. Este vale para aprender. Veja a [comparação](docs/01-compras.md).
>
> **Ainda não foi construído nem simulado.** Peso, força e encaixes foram conferidos por cálculo e no modelo 3D.

## Passo a passo

1. [`docs/01`](docs/01-compras.md): comparação e lista de compras
2. [`docs/02`](docs/02-impressao-3d.md): impressão e mensagem para o vizinho
3. [`docs/03`](docs/03-montagem.md): montagem e fiação
4. [`docs/04`](docs/04-programa-e-voo.md): programa, testes e primeiro voo
5. [`docs/05`](docs/05-camera.md): câmera, como segunda etapa

Peças prontas em [`impressao/`](impressao). `python3 ferramentas/calculos.py` refaz as contas; `ferramentas/pecas.py` refaz as peças.
