# Testes

## No simulador

Voos no simulador oficial do ArduCopter 4.7.3, com o peso, os motores, a bateria e os parâmetros deste projeto.
Todos pousaram sozinhos no ponto de partida.

| Cenário | Tempo | Bateria gasta |
|---|---|---|
| Filmagem: 6 min parado a 280 m, e volta | 8,4 min | 53% |
| Ida e volta a 2 km, sem vento | 7,7 min | 48% |
| Ida e volta a 2 km, vento de 5 m/s | 7,7 min | 48% |
| Ida e volta a 2 km, vento de 8 m/s contra na volta | 7,7 min | 49% |
| Perda do rádio a 2 km: voltou sozinho | 7,5 min | 47% |
| Ida e volta a 2 km, campo a 1000 m de altitude | 7,7 min | 48% |
| Cerca de 300 m: virou em 305 m e voltou | 2,7 min | 15% |
| Parado até a bateria chegar a 35%: voltou sozinho | 11,3 min | 72% |

A cerca foi ampliada para 2,1 km **só no simulador**.

**O que ele não prova:** sinal de rádio e de vídeo, vibração, resistência das peças, fiação e qualidade da imagem. O arrasto do
drone é uma estimativa; por isso o gasto com vento forte pode ser maior. Com 8 m/s a inclinação chegou ao limite de 30°:
**é o teto, não o recomendado**. Voe com até 5 m/s.

## Na bancada, sem hélices

- [ ] Peso total de até 1,4 kg, equilibrado no centro.
- [ ] Nenhum curto no XT60; tensão certa na tela.
- [ ] Motores na ordem e no sentido certos, sem esquentar.
- [ ] Rádio desligado: a tela mostra falha de rádio e o modo muda para RTL ou desarma.
- [ ] Chave do canal 8 para os motores.
- [ ] Puxe cada motor com a mão, com uns 2 kg de força: nada estala nem gira no tubo.

## No campo

Área aberta, sem pessoas a menos de 30 m, vento fraco. Só passe para a etapa seguinte se a anterior foi limpa.

1. **Pairar a 2 m por 1 min**, em AltHold e depois Loiter. Pouse e sinta a temperatura dos motores: dá para manter o dedo.
2. **Ver o registro** no Mission Planner: vibração (`VIBE`) abaixo de 30 m/s². Ajuste o filtro com a rotação real.
3. **AUTOTUNE** a 10 m, sem vento e sem a câmera cara, se quiser poupá-la.
4. **RTL** a 30 m, e depois a 100 m.
5. **Perda de rádio:** a 50 m, desligue o transmissor. Ele deve voltar. Tenha o dedo pronto para religar.
6. **Bateria:** fique parado a 5 m até 35% e veja se ele volta. Anote o tempo; compare com os ~11 min daqui.
7. **Distância**, até 300 m, de 50 em 50 m, olhando o sinal (LQ) e a imagem.
8. Só então, filmagem.

Inspecione as peças impressas a cada voo. **Trincou, trocou**: não cole.
