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

## Estado del proyecto (actualizado 2026-11-13)
- Fases A a D completadas: setup, hero y resultados, resto de secciones, pulido. Lighthouse 91–100 en todo.
- Repo público: https://github.com/jsandoval-08/proxima-centauri (rama `main`).
- En línea: https://jsandoval-08.github.io/proxima-centauri/ . Cada push a `main` despliega solo con `.github/workflows/deploy.yml`.
- Actualización 13 nov 2026: cuenta regresiva al lanzamiento final (2 dic 2026, 7:00 a. m. Culiacán, `lanzamiento.objetivo` en el JSON), identificación "Equipo 03 · Grupo 3" en el header, predicción final experimental 49–57 m (central 54 m) y bitácora de pruebas (`pruebas` en el JSON).
- Pendientes:
  - Dominio real del profesor: compilar con `SITE=https://midominio.mx` y sin `BASE_PATH` (ver README) y actualizar `sitio.url` en `src/data/mision.json`.
  - Reemplazar la curva predicha (`prediccion.curva`, hoy estimada con una parábola) por la salida del modelo final de MATLAB.
  - Tras el lanzamiento: llenar `real`, `lanzamiento` y `puntos_vuelo` en `mision.json`, y verificar visualmente el error % y los puntos reales con datos de verdad.
  - Actualizar estados de la bitácora conforme avancen las fases (hoy: Fase 1 completada; Fases 2 y 3 en curso).
  - Fotos del equipo: ruta en `foto` y archivo en `public/`.
- Decisiones ya confirmadas por el equipo:
  - Dirección visual: "Centro de control" con toques de "Órbita profunda".
  - Simplificaciones del modelo MATLAB: movimiento vertical, densidad y Cd constantes, curva de empuje aproximada, masa constante y arrastre lineal en el paracaídas.
  - El logo oficial va sin margen blanco exterior.
- Notas técnicas: en Windows, al probar `BASE_PATH=/x/` desde Git Bash anteponer `MSYS_NO_PATHCONV=1`. La imagen Open Graph se regenera con `node scripts/og.mjs`.
