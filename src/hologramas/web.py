"""Página: pirâmide de acrílico sobre o tablet, figura flutuando dentro."""

PAGINA = """<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ARA 884 · Py Hologramas</title>
<style>
  * { box-sizing: border-box; }
  body { margin:0; font-family: Georgia, 'Times New Roman', serif;
         background:#241a12; color:#f3e9d7;
         background-image: repeating-linear-gradient(90deg,#2b2015 0 90px,#241a12 90px 92px); }
  header { padding:18px 26px 4px; display:flex; align-items:baseline; gap:16px; flex-wrap:wrap; }
  h1 { margin:0; font-size:30px; letter-spacing:.5px; }
  h1 .num { color:#f2b33d; }
  .slogan { font-style:italic; color:#c9b48f; }
  main { display:grid; grid-template-columns: minmax(340px,1.15fr) minmax(300px,.85fr);
         gap:22px; padding:14px 26px 30px; max-width:1180px; margin:0 auto; }
  @media (max-width:820px){ main{grid-template-columns:1fr;} }
  /* ---- o tablet deitado na mesa ---- */
  .tablet { background:#10181d; border:3px solid #39434a; border-radius:26px;
            padding:22px 22px 30px; box-shadow:0 24px 44px rgba(0,0,0,.55),
            inset 0 0 0 2px #05090c; position:relative; }
  .tablet::after { content:""; position:absolute; left:50%; bottom:9px;
            width:9px; height:9px; margin-left:-4px; border-radius:50%;
            background:#2c383f; box-shadow:inset 0 1px 2px #000; }
  .tela { background:#000; border-radius:8px; aspect-ratio: 4/3; position:relative;
          overflow:hidden; }
  .vista { position:absolute; width:34%; aspect-ratio:1; opacity:.92;
           filter:drop-shadow(0 0 10px rgba(242,179,61,.45)); }
  .vista svg { width:100%; height:100%; }
  .vista.norte { left:33%; top:1%; transform:rotate(180deg); }
  .vista.sul   { left:33%; bottom:1%; }
  .vista.oeste { left:1%; top:33%; transform:rotate(90deg); }
  .vista.leste { right:1%; top:33%; transform:rotate(270deg); }
  /* ---- a pirâmide de acrílico ---- */
  .piramide { position:absolute; left:50%; top:50%; width:46%; aspect-ratio:1;
              transform:translate(-50%,-58%); pointer-events:none; }
  .face { position:absolute; inset:0;
          clip-path:polygon(38% 6%, 62% 6%, 100% 100%, 0 100%);
          background:linear-gradient(180deg, rgba(190,235,245,.05),
                     rgba(160,220,240,.20) 78%, rgba(190,235,245,.30)); }
  .face.esq { clip-path:polygon(38% 6%, 50% 6%, 50% 100%, 0 100%);
              background:linear-gradient(90deg, rgba(160,220,240,.22),
                         rgba(190,235,245,.03)); }
  .face.dir { clip-path:polygon(50% 6%, 62% 6%, 100% 100%, 50% 100%);
              background:linear-gradient(270deg, rgba(160,220,240,.20),
                         rgba(190,235,245,.02)); }
  .arestas { position:absolute; inset:0; width:100%; height:100%; }
  .figura { position:absolute; left:50%; top:56%; width:52%; aspect-ratio:1;
            transform:translate(-50%,-50%);
            filter:drop-shadow(0 0 16px rgba(242,179,61,.75));
            animation: flutua 3.6s ease-in-out infinite; }
  .figura svg { width:100%; height:100%; }
  @keyframes flutua { 0%,100%{ transform:translate(-50%,-54%); }
                      50%{ transform:translate(-50%,-44%); } }
  .sombra { position:absolute; left:50%; bottom:9%; width:34%; height:5%;
            transform:translateX(-50%); border-radius:50%;
            background:radial-gradient(ellipse, rgba(242,179,61,.35), transparent 70%);
            animation: sombra 3.6s ease-in-out infinite; }
  @keyframes sombra { 0%,100%{ transform:translateX(-50%) scale(.82); opacity:.7; }
                      50%{ transform:translateX(-50%) scale(1.05); opacity:1; } }
  .legenda { text-align:center; color:#a68f68; font-style:italic; margin:12px 4px 0; }
  /* ---- ficha de corte, papel sobre a mesa ---- */
  .ficha { background:#f6eeda; color:#33271a; border-radius:4px; padding:20px 22px;
           box-shadow:0 16px 30px rgba(0,0,0,.45); transform:rotate(.4deg);
           background-image:repeating-linear-gradient(#f6eeda 0 27px,#e7d9bd 27px 28px); }
  .ficha h2 { margin:0 0 4px; font-size:21px; border-bottom:2px solid #b3543a;
              padding-bottom:6px; }
  .ficha label { display:block; margin:13px 0 3px; font-size:14px; }
  .ficha input[type=range] { width:100%; accent-color:#b3543a; }
  .ficha select { width:100%; padding:7px; font-family:inherit; font-size:15px;
                  background:#fffaf0; border:1px solid #c9b48f; border-radius:3px; }
  .valor { font-family:'Courier New',monospace; font-weight:bold; color:#8a3b26; }
  button { margin-top:18px; width:100%; padding:12px; font-family:inherit;
           font-size:17px; background:#b3543a; color:#fff6e8; border:none;
           border-radius:4px; cursor:pointer; box-shadow:0 3px 0 #7e3a27; }
  button:active { transform:translateY(2px); box-shadow:0 1px 0 #7e3a27; }
  #resultado { margin-top:16px; font-family:'Courier New',monospace;
               font-size:14px; line-height:1.65; white-space:pre-wrap; }
  #avisos { margin-top:8px; font-size:13.5px; color:#7e3a27; }
  #quatro { margin-top:14px; text-align:center; }
  #quatro svg { width:210px; height:210px; border:2px solid #33271a; }
  footer { text-align:center; color:#8a7554; padding:0 20px 26px; font-size:14px; }
</style></head><body>
<header>
  <h1><span class="num">ARA 884</span> · Py Hologramas</h1>
  <span class="slogan">presenças projetadas — quatro reflexos, uma figura no ar</span>
</header>
<main>
  <section>
    <div class="tablet"><div class="tela" id="tela">
      <div class="vista norte"></div><div class="vista sul"></div>
      <div class="vista oeste"></div><div class="vista leste"></div>
      <div class="piramide">
        <div class="face esq"></div><div class="face dir"></div><div class="face"></div>
        <svg class="arestas" viewBox="0 0 100 100" preserveAspectRatio="none">
          <polygon points="38,6 62,6 100,100 0,100" fill="none"
                   stroke="#bfe9f2" stroke-width="1.1" opacity=".85"/>
          <line x1="50" y1="6" x2="50" y2="100" stroke="#bfe9f2"
                stroke-width=".7" opacity=".55"/>
        </svg>
        <div class="sombra"></div>
        <div class="figura" id="figura"></div>
      </div>
    </div></div>
    <p class="legenda">a pirâmide de acrílico pousada no tablet: cada face a 45°
       devolve uma vista, e no meio a figura flutua</p>
  </section>
  <section class="ficha">
    <h2>Ficha de corte da pirâmide</h2>
    <label>Largura da tela: <span class="valor" id="v-largura">24 cm</span></label>
    <input type="range" id="largura" min="10" max="60" step="0.5" value="24">
    <label>Altura da tela: <span class="valor" id="v-altura">17 cm</span></label>
    <input type="range" id="altura" min="8" max="45" step="0.5" value="17">
    <label>Tamanho da figura: <span class="valor" id="v-tamanho">62%</span></label>
    <input type="range" id="tamanho" min="25" max="95" step="1" value="62">
    <label>Quem vai flutuar?</label>
    <select id="conteudo">
      <option value="peixe" selected>peixe</option><option value="foguete">foguete</option>
      <option value="coracao">coração</option><option value="estrela">estrela</option>
      <option value="planeta">planeta</option>
    </select>
    <label>Cor da presença</label>
    <select id="cor">
      <option value="dourado" selected>dourado</option><option value="ciano">ciano</option>
      <option value="coral">coral</option><option value="verde">verde</option>
      <option value="rosa">rosa</option><option value="branco">branco</option>
    </select>
    <button id="projetar">Projetar a presença</button>
    <div id="resultado">ajuste a tela e aperte o botão — as medidas de corte
aparecem aqui, com o SVG das 4 vistas pronto para a tela.</div>
    <div id="avisos"></div>
    <div id="quatro"></div>
  </section>
</main>
<footer>100% local em 127.0.0.1:8840 · sem rede, sem telemetria · o preto da tela é a transparência do acrílico</footer>
<script>
const $ = id => document.getElementById(id);
const FIGURAS = {
  peixe: c => `<svg viewBox="-50 -50 100 100"><path d="M-42 0 Q-12 -30 22 -16 L44 -34 L38 0 L44 34 L22 16 Q-12 30 -42 0 Z" fill="${c}"/><circle cx="-24" cy="-6" r="5" fill="#10222b"/></svg>`,
  foguete: c => `<svg viewBox="-50 -50 100 100"><path d="M0 -46 Q20 -18 16 18 L-16 18 Q-20 -18 0 -46 Z" fill="${c}"/><circle cx="0" cy="-12" r="9" fill="#10222b"/><path d="M-9 22 Q0 48 9 22 Q0 30 -9 22 Z" fill="#ff8a3d"/></svg>`,
  coracao: c => `<svg viewBox="-50 -50 100 100"><path d="M0 40 C-44 8 -38 -34 -14 -34 C-4 -34 0 -26 0 -20 C0 -26 4 -34 14 -34 C38 -34 44 8 0 40 Z" fill="${c}"/></svg>`,
  estrela: c => `<svg viewBox="-50 -50 100 100"><polygon points="0,-44 11,-15 42,-14 17,6 26,36 0,18 -26,36 -17,6 -42,-14 -11,-15" fill="${c}"/></svg>`,
  planeta: c => `<svg viewBox="-50 -50 100 100"><circle r="27" fill="${c}"/><ellipse cy="4" rx="47" ry="13" fill="none" stroke="${c}" stroke-width="6" opacity=".8" transform="rotate(-14)"/></svg>`
};
const CORES = {dourado:"#f2b33d", ciano:"#37c8d9", coral:"#ff7a5c",
               verde:"#5fd68a", rosa:"#f27bb5", branco:"#f4f6f8"};
function desenhar() {
  const svg = FIGURAS[$("conteudo").value](CORES[$("cor").value]);
  document.querySelectorAll(".vista").forEach(v => v.innerHTML = svg);
  $("figura").innerHTML = svg;
  $("v-largura").textContent = $("largura").value + " cm";
  $("v-altura").textContent = $("altura").value + " cm";
  $("v-tamanho").textContent = $("tamanho").value + "%";
}
["largura","altura","tamanho","conteudo","cor"].forEach(id =>
  $(id).addEventListener("input", desenhar));
desenhar();
$("projetar").addEventListener("click", async () => {
  const corpo = { largura_tela_cm: +$("largura").value,
                  altura_tela_cm: +$("altura").value,
                  tamanho_relativo: +$("tamanho").value / 100,
                  conteudo: $("conteudo").value, cor: $("cor").value };
  const r = await fetch("/api/projetar", { method:"POST",
    headers:{"Content-Type":"application/json"}, body: JSON.stringify(corpo) });
  const d = await r.json();
  if (!r.ok) { $("resultado").textContent = "erro: " + d.erro; return; }
  const p = d.piramide_cm, f = p.face_trapezio;
  $("resultado").textContent =
    `base ${p.base} cm · topo ${p.topo} cm · altura ${p.altura} cm\\n` +
    `faces a ${p.angulo_face_graus}° · 4 trapézios de ${f.base_maior} × ` +
    `${f.base_menor} cm, chapa de ${f.altura_chapa} cm\\n` +
    `acrílico: ${p.area_acrilico_cm2} cm² de ${p.espessura_recomendada_mm} mm · ` +
    `figura de ${d.figura.tamanho_virtual_cm} cm no ar`;
  $("avisos").innerHTML = d.avisos.map(a => "• " + a).join("<br>");
  $("quatro").innerHTML = d.svg_quatro_vistas;
});
</script></body></html>
"""
