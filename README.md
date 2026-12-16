# ARA 884 · Py Hologramas

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="120" align="left" alt="logo do ARA 884">

**Presenças projetadas — quatro reflexos, uma figura no ar.**

O ARA 884 calcula a pirâmide holográfica de *Pepper's ghost* para a sua
tela: quatro faces de acrílico a 45° pousadas sobre o tablet refletem
quatro vistas do mesmo conteúdo e, no centro, aparece uma presença
flutuando — um peixe dourado, um foguete, um planeta com anel. Você diz o
tamanho da tela; ele devolve as medidas de corte dos 4 trapézios, a área e
a espessura do acrílico, os avisos que importam (brilho, figura grande
demais, fundo preto puro) e o SVG das 4 vistas pronto para exibir em tela
cheia. Tudo local, só biblioteca padrão do Python, zero dependências.

<br clear="left">

## O que ele faz

- **Geometria da pirâmide** a partir da tela: base quadrada que cabe com
  margem, topo truncado, altura, ângulo das faces (45°), trapézio de cada
  face (base maior, base menor, altura da chapa, lado inclinado), área
  total de acrílico e espessura recomendada.
- **Layout das 4 vistas** (norte, leste, sul, oeste): centro, tamanho e
  giro de cada uma no quadrado da tela — quem olha de cada lado da mesa
  vê a figura de pé.
- **SVG das 4 vistas** gerado pelo código: fundo preto puro (é o preto
  que vira transparência no acrílico) e cinco conteúdos desenhados à mão
  — peixe, foguete, coração, estrela e planeta — em seis cores.
- **Avisos práticos**: brilho baixo some em sala clara, figura grande
  demais vaza pelas arestas, pirâmide pequena pede corte preciso.
- **Página-objeto**: o tablet deitado na mesa de madeira, a pirâmide de
  acrílico com as arestas brilhando e a figura flutuando dentro, ao lado
  da ficha de corte em papel pautado.

## Demo (saída real, determinística)

```console
$ ./bin/ara884 demo
ARA 884 · Py Hologramas — demo (2026-12-16)
Peixe dourado sobre o tablet:
  tela 24.0×17.0 cm → pirâmide de base 15.0 cm, topo 2.7 cm, altura 6.15 cm, faces a 45.0°
  corte: 4 trapézios (base maior 15.0 cm, base menor 2.7 cm, chapa 8.7 cm, lado 10.65 cm)
  acrílico: 307.9 cm² de 2 mm
  presença: peixe dourado de 7.63 cm flutuando no centro
  vista norte: centro [400.0, 160.0] px, tamanho 272.0 px, giro 180.0°
  vista leste: centro [640.0, 400.0] px, tamanho 272.0 px, giro 270.0°
  vista sul: centro [400.0, 640.0] px, tamanho 272.0 px, giro 0.0°
  vista oeste: centro [160.0, 400.0] px, tamanho 272.0 px, giro 90.0°
  aviso: fundo preto puro nas 4 vistas: é o preto que vira transparência no acrílico
tablet 24×17 cm → pirâmide de base 15.0 cm, altura 6.15 cm, faces a 45.0°; peixe dourado de 7.63 cm flutuando no centro
```

## A página e o gráfico

![print da página](assets/print.png)

![planta das 4 vistas e corte lateral](assets/grafico.svg)

O gráfico é gerado pelo próprio código (`./bin/ara884 grafico`), de forma
determinística byte a byte — o `make check` confere com `diff`.

## Como rodar

Requer Python 3.10+. Sem instalar nada:

```bash
./bin/ara884 demo                                   # demonstração offline
./bin/ara884 projetar exemplo/piramide.json         # medidas de corte
./bin/ara884 projetar exemplo/piramide.json --svg vistas.svg   # + SVG p/ a tela
./bin/ara884 projetar exemplo/piramide.json --json  # saída em JSON
./bin/ara884 grafico assets/grafico.svg             # planta + corte lateral
./bin/ara884 serve                                  # http://127.0.0.1:8840
./bin/ara884 --version
```

O pedido é um JSON simples (veja `exemplo/piramide.json`):
`largura_tela_cm`, `altura_tela_cm`, `margem_cm`, `topo_relativo`,
`conteudo` (`peixe`, `foguete`, `coracao`, `estrela`, `planeta`), `cor`
(`dourado`, `ciano`, `coral`, `verde`, `rosa`, `branco`),
`tamanho_relativo`, `rotacao_graus` e `brilho_pct`. Para montar: corte os
4 trapézios, cole as arestas com fita transparente, pouse a pirâmide no
centro do SVG em tela cheia, brilho no máximo e luz da sala apagada.

## API JSON (só em 127.0.0.1:8840)

| Rota | O que devolve |
|---|---|
| `GET /api/health` | `{"ok": true, "agente": "ara884", "porta": 8840}` |
| `GET /api/demo` | o projeto da demo (peixe dourado no tablet 24×17) |
| `POST /api/projetar` | corpo = pedido JSON; devolve medidas, vistas, avisos e `svg_quatro_vistas` |
| `GET /` | a página do tablet com a pirâmide |

## Testes

```bash
make test    # 12 testes: geometria, layout, SVG, servidor
make check   # testes + demo + projeto do exemplo + gráfico com diff
```

## Privacidade

Local e privado por construção: o servidor escuta só em `127.0.0.1:8840`,
não há rede externa, CDN, telemetria nem dependências — só a biblioteca
padrão do Python. Suas medidas de tela e suas presenças nunca saem da
máquina.

## Licença

MIT — Copyright (c) 2026 allyxzs. Veja [LICENSE](LICENSE).
