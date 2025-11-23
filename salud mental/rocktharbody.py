<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width,initial-scale=1" />
  <title>Corazón que se mueve</title>
  <style>
    /* reset básico */
    * { box-sizing: border-box; margin: 0; padding: 0; }

    html, body {
      height: 100%;
      background: linear-gradient(180deg, #0f0620 0%, #2b0033 60%);
      font-family: system-ui, -apple-system, "Segoe UI", Roboto, Arial;
      display: flex;
      align-items: center;
      justify-content: center;
      color: #fff;
    }

    .scene {
      width: 100%;
      max-width: 900px;
      height: 70vh;
      display: flex;
      align-items: center;
      justify-content: center;
      position: relative;
      overflow: hidden;
    }

    /* contenedor del corazón que mueve */
    .heart-wrap {
      position: absolute;
      left: 50%;
      top: 50%;
      transform: translate(-50%, -50%);
      will-change: transform;
      /* movimiento horizontal y ligero desplazamiento vertical */
      animation: glideX 6s ease-in-out infinite;
    }

    /* el corazón puro hecho con transform + pseudo-elementos */
    .heart {
      width: 120px;
      height: 120px;
      background: linear-gradient(180deg, #ff4d8a 0%, #ff1f6b 60%);
      transform: rotate(45deg);
      border-radius: 15px 15px 0 0;
      box-shadow: 0 10px 30px rgba(0,0,0,0.45), 0 0 30px rgba(255,90,150,0.12) inset;
      position: relative;
      display: inline-block;
      /* latido */
      animation: beat 1s ease-in-out infinite;
    }

    .heart::before,
    .heart::after {
      content: "";
      position: absolute;
      width: 120px;
      height: 120px;
      background: linear-gradient(180deg, #ff4d8a 0%, #ff1f6b 60%);
      border-radius: 50%;
      top: -60px;
      left: 0;
      transform: rotate(0deg);
      box-shadow: 0 10px 30px rgba(0,0,0,0.25);
    }

    .heart::after {
      left: -60px;
      top: 0;
    }

    /* pequeños destellos dentro del corazón */
    .heart .glow {
      position: absolute;
      width: 60%;
      height: 60%;
      left: 15%;
      top: 15%;
      border-radius: 50%;
      background: radial-gradient(circle at 30% 30%, rgba(255,255,255,0.45), rgba(255,255,255,0.05) 30%, transparent 60%);
      filter: blur(6px);
      transform: rotate(-45deg);
      pointer-events: none;
      mix-blend-mode: screen;
    }

    /* animaciones */
    @keyframes beat {
      0%   { transform: rotate(45deg) scale(1); }
      25%  { transform: rotate(45deg) scale(0.92); }
      50%  { transform: rotate(45deg) scale(1.06); }
      75%  { transform: rotate(45deg) scale(0.98); }
      100% { transform: rotate(45deg) scale(1); }
    }

    @keyframes glideX {
      0%   { transform: translate(calc(-50% - 80px), -50%) translateY(-6px); }
      25%  { transform: translate(calc(-50% + 120px), -50%) translateY(2px); }
      50%  { transform: translate(calc(-50% - 40px), -50%) translateY(6px); }
      75%  { transform: translate(calc(-50% + 80px), -50%) translateY(2px); }
      100% { transform: translate(calc(-50% - 80px), -50%) translateY(-6px); }
    }

    /* texto pequeño explicativo */
    .label {
      position: absolute;
      bottom: 24px;
      left: 50%;
      transform: translateX(-50%);
      font-size: 14px;
      color: rgba(255,255,255,0.9);
      text-shadow: 0 3px 14px rgba(0,0,0,0.45);
      opacity: 0.95;
    }

    /* responsividad: corazón más pequeño en pantallas pequeñas */
    @media (max-width: 480px) {
      .heart { width: 80px; height: 80px; }
      .heart::before, .heart::after { width: 80px; height: 80px; top: -40px; left: 0; }
      .heart::after { left: -40px; top: 0; }
    }
  </style>
</head>
<body>
  <div class="scene">
    <div class="heart-wrap" aria-hidden="true">
      <div class="heart">
        <div class="glow"></div>
      </div>
    </div>

    <div class="label">Corazón que se mueve y late — guarda como <code>index.html</code> y ábrelo</div>
  </div>
</body>
</html>
<footer