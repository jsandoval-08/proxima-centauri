# Próxima Centauri · Landing Rocket Tec Sinaloa 2026

Sitio 100 % estático (Astro, `output: 'static'`, sin backend). Equipo de cohete del Tec de Monterrey, Campus Sinaloa.
El reto se gana prediciendo el vuelo lo más cerca posible del real con el altímetro intacto (no gana quien vuela más alto).

## Reglas de datos
- Todos los datos (predicciones, resultados, equipo, bitácora, fecha) viven en `src/data/mision.json`. No dupliques datos en componentes.
- Actualizar tras el lanzamiento = editar solo ese JSON. Valores `null` en `real` se muestran como "Pendiente de lanzamiento" sin romper el diseño.
- Error absoluto y error % = |predicho − real| / real × 100, calculados en build desde el JSON (usar el valor `central`). Nunca hardcodear resultados.
- Valores con `"estimado": true` se muestran marcados como "estimado".

## Identidad visual (respetar exacto)
- Estilo "HUD de misión": fondo oscuro, retícula sutil, esquinas de mira en cian, etiquetas tipo telemetría en monoespaciada, líneas de 1–2 px. Sin degradados chillones, sin emojis, sin sombras realistas.
- Paleta (variables en `src/styles/tokens.css`; no agregar otros colores):
  Negro Espacial #0A0E1C (fondo) · Azul Noche #141D40 · Azul Órbita #23346A · Cian Centauri #3FF0E0 (acento principal) · Violeta Nebulosa #7B3CFF (acento secundario) · Blanco #FFFFFF.
- Tipografía: Montserrat 800–900 para títulos; JetBrains Mono para datos y etiquetas HUD (Google Fonts).
- Logo: `assets/logo-proxima-centauri.svg` (copias en `public/` y `src/assets/`). El logo oficial es SIN margen blanco exterior (`assets/logo-proxima-centauri-calcomania.svg` conserva la versión con margen, solo para la calcomanía). Usar TAL CUAL: no redibujar ni cambiar proporciones, colores o tipografía. Va en header, hero y favicon.
- Nombre: "PRÓXIMA" en blanco, "CENTAURI" en cian.
- Contraste AA mínimo (texto 4.5:1).
- Etiquetas del equipo: "Líder de equipo" en violeta; "Integrante" con contorno cian. Sin fotos por ahora: iniciales en hexágono con trazo cian; campo `foto` opcional en el JSON.

## Calidad
- Español de México, con acentos correctos y sin errores ortográficos.
- Mobile first, HTML semántico, foco visible, respetar `prefers-reduced-motion` (desactivar animaciones).
- Lighthouse ≥ 90 en todo; metadatos SEO y Open Graph con el logo.
- Animaciones con CSS/JS ligero; sin librerías pesadas.

## Flujo
- Trabajo por fases (A setup, B header+hero+resultados, C resto de secciones, D pulido/README/build). Esperar confirmación entre fases; proponer 2 direcciones visuales antes de la Fase B.
- Commit al terminar cada fase, con mensajes claros en español.
- Comandos: `npm run dev`, `npm run build`, `npm run preview`.

## Estado del proyecto (actualizado 2026-12-06)
- Fases A a D completadas. Repo: https://github.com/jsandoval-08/proxima-centauri (rama `main`). En línea: https://jsandoval-08.github.io/proxima-centauri/ ; cada push a `main` despliega con `.github/workflows/deploy.yml`.
- Actualización 6 dic 2026 (post-lanzamiento): lanzamiento final "Misión GAMMA" el 4 dic 2026, 8:39 a. m. Altímetro 63 m, intacto. Predicción oficial MATLAB 61.4 m (rango ±1σ 54.9–67.9, Monte Carlo N = 2000, masa medida 49.1 g); RPL 56.8 m como comparación (`prediccion.alternativa`). Eyección real 4.58 s vs 4.11 s. Tiempo al apogeo, descenso y tiempo total quedan en `null` = "No medible" (el video no lo permitió). Curva predicha = salida del modelo final. Cuenta regresiva retirada (`lanzamiento.objetivo: null`). Oscar Ureta salió del equipo.
- Reestructura 6 dic 2026: la página sigue las 12 secciones del checklist del profe (01 identidad · 02 equipo · 03 misión · 04 ruta · 05 diseño y manufactura · 06 experimentación · 07 física del vuelo · 08 campaña · 09 resultados · 10 aprendizajes · 11 documentación). Las series F(t), a(t), v(t), s(t) y la curva del motor viven en `src/data/fisica.json`, generado con `python3 scripts/fisica.py` (no editar a mano). Fotos y videos se declaran en `medios` del JSON (rutas relativas a `public/`, videos como URL de YouTube); null o lista vacía = no se muestra, sin placeholders.
- Pendientes:
  - Fotos faltantes (impresión 3D, ensamble, cohete terminado, prueba estática, MATLAB final, RPL, individuales de Javier, Gabriel y Jesús) y URL del sitio oficial de Rocket Tec Sinaloa 2026 (`documentacion.enlaces`). PDF del IMRaD autorizado en `documentacion.reporte_url`.
  - Dominio real del profesor: compilar con `SITE=https://midominio.mx` y sin `BASE_PATH` (ver README) y actualizar `sitio.url` en `src/data/mision.json`.
  - Fotos del equipo: ruta en `foto` y archivo en `public/`.
- Decisiones ya confirmadas por el equipo:
  - Dirección visual: "Centro de control" con toques de "Órbita profunda".
  - Modelo MATLAB final: 1D vertical, RK4 (1 ms), curva PASCO, masa variable, arrastre cuadrático calibrado con el vuelo del 25 nov, Monte Carlo para la incertidumbre.
  - El logo oficial va sin margen blanco exterior.
- Notas técnicas: en Windows, al probar `BASE_PATH=/x/` desde Git Bash anteponer `MSYS_NO_PATHCONV=1`. La imagen Open Graph se regenera con `node scripts/og.mjs`.
