/* Luz refletida pela água na parede (cáustica).
   Soma de ondas -> curvatura da superfície -> onde a luz se concentra, brilha.
   Meia resolução, 30 quadros por segundo; para com a aba escondida e fica
   parada para quem pediu menos movimento. Sem WebGL, o fundo segue normal. */
(() => {
  const tela = document.getElementById('agua');
  if (!tela) return;
  const gl = tela.getContext('webgl', { alpha: true, antialias: false, powerPreference: 'low-power' });
  if (!gl) return;

  const VERT = 'attribute vec2 a; void main(){ gl_Position = vec4(a, 0.0, 1.0); }';
  const FRAG = `
  precision highp float;
  uniform vec2 r; uniform float t; uniform float forca;

  // acumula a curvatura (segundas derivadas) de cada onda
  void onda(vec2 q, vec2 k, float a, float w, float f, inout vec3 c) {
    float s = -a * sin(dot(k, q) + w * t + f);
    c += s * vec3(k.x * k.x, k.y * k.y, k.x * k.y);
  }

  float luz(vec2 q) {
    q += 0.38 * vec2(sin(q.y * 1.3 + t * 0.21), sin(q.x * 1.1 - t * 0.17));
    q += 0.16 * vec2(sin(q.y * 2.9 - t * 0.33), sin(q.x * 2.3 + t * 0.27));
    vec3 c = vec3(0.0);
    onda(q, vec2( 1.7,  1.1), 0.130,  0.55, 0.0, c);
    onda(q, vec2(-1.3,  2.1), 0.100,  0.48, 1.7, c);
    onda(q, vec2( 2.6, -1.4), 0.060, -0.70, 4.1, c);
    onda(q, vec2( 0.6,  3.3), 0.050,  0.62, 2.6, c);
    onda(q, vec2(-3.4, -1.9), 0.032,  0.90, 5.2, c);
    onda(q, vec2( 3.1,  3.4), 0.022, -1.05, 0.9, c);
    float det = (1.0 + c.x) * (1.0 + c.y) - c.z * c.z;
    return 0.24 / (abs(det) + 0.24);
  }

  void main() {
    vec2 uv = gl_FragCoord.xy / r;
    float lado = min(r.x, r.y * 1.5);
    vec2 p = gl_FragCoord.xy / lado;
    p.y += p.x * 0.20;                      // parede vista de lado, como no vídeo
    vec2 q = vec2(p.x * 6.2, p.y * 15.0);    // achatado: raios deitados
    // duas camadas multiplicadas quebram os laços em lampejos curtos
    float l1 = luz(q), l2 = luz(q * vec2(0.71, 0.83) + 7.3);
    float l = l1 * (0.35 + 0.95 * l2);
    l = smoothstep(0.14, 0.92, l);

    // a luz chega em manchas que vão e voltam
    float m = 0.5 + 0.5 * sin(p.x * 2.7 + t * 0.13 + 1.6 * sin(p.y * 2.3 - t * 0.09));
    m *= 0.55 + 0.45 * sin(p.y * 3.4 - p.x * 1.3 + t * 0.16);
    m = 0.22 + 0.78 * clamp(m, 0.0, 1.0);

    // mais fraca atrás do texto (esquerda) e em tela estreita
    float larga = step(1.15, r.x / r.y);
    float borda = smoothstep(0.80, 0.92, uv.y);     // acima do texto pode brilhar
    float area = mix(mix(0.24, 0.65, borda),
                     mix(mix(0.24, 0.75, borda), 1.0, smoothstep(0.52, 0.82, uv.x)), larga);
    float base = smoothstep(-0.1, 0.45, uv.y);

    float a = l * m * area * base * forca * 0.95;
    a += (fract(sin(dot(gl_FragCoord.xy, vec2(12.9898, 78.233))) * 43758.5453) - 0.5) / 255.0;
    a = clamp(a, 0.0, 0.5);
    vec3 cor = mix(vec3(0.82, 0.45, 0.24), vec3(0.96, 0.92, 0.87), smoothstep(0.1, 0.75, l));
    gl_FragColor = vec4(cor * a, a);
  }`;

  const monta = (tipo, fonte) => {
    const s = gl.createShader(tipo);
    gl.shaderSource(s, fonte); gl.compileShader(s);
    if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) { console.warn('agua:', gl.getShaderInfoLog(s)); return null; }
    return s;
  };
  const v = monta(gl.VERTEX_SHADER, VERT), f = monta(gl.FRAGMENT_SHADER, FRAG);
  if (!v || !f) return;
  const prog = gl.createProgram();
  gl.attachShader(prog, v); gl.attachShader(prog, f); gl.linkProgram(prog);
  if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) return;
  gl.useProgram(prog);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  const a = gl.getAttribLocation(prog, 'a');
  gl.enableVertexAttribArray(a);
  gl.vertexAttribPointer(a, 2, gl.FLOAT, false, 0, 0);
  const uR = gl.getUniformLocation(prog, 'r');
  const uT = gl.getUniformLocation(prog, 't');
  const uF = gl.getUniformLocation(prog, 'forca');

  const menos = window.matchMedia('(prefers-reduced-motion: reduce)');
  const interna = !document.querySelector('.hero'); // página de projeto: só texto, luz pela metade
  let pedido = 0, ultimo = 0, tempo = 12;

  const mede = () => {
    tela.width = Math.max(1, Math.round(window.innerWidth / 2));
    tela.height = Math.max(1, Math.round(window.innerHeight / 2));
    gl.viewport(0, 0, tela.width, tela.height);
  };
  const desenha = () => {
    // forte na abertura, discreta no resto da página para não brigar com a leitura
    const desceu = Math.min(1, window.scrollY / (window.innerHeight * 0.9));
    gl.uniform2f(uR, tela.width, tela.height);
    gl.uniform1f(uT, tempo);
    gl.uniform1f(uF, interna ? 0.5 : 1 - 0.65 * desceu);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
  };
  const passo = (agora) => {
    pedido = requestAnimationFrame(passo);
    if (agora - ultimo < 32) return;
    tempo += Math.min(0.1, (agora - ultimo) / 1000) * 1.15;
    ultimo = agora;
    desenha();
  };
  const decide = () => {
    cancelAnimationFrame(pedido); pedido = 0;
    if (menos.matches) desenha();
    else if (!document.hidden) { ultimo = performance.now(); pedido = requestAnimationFrame(passo); }
  };

  window.addEventListener('resize', () => { mede(); desenha(); });
  window.addEventListener('scroll', () => { if (menos.matches) desenha(); }, { passive: true });
  document.addEventListener('visibilitychange', decide);
  menos.addEventListener('change', decide);
  tela.addEventListener('webglcontextlost', () => { cancelAnimationFrame(pedido); tela.style.display = 'none'; });
  mede(); decide();
})();
