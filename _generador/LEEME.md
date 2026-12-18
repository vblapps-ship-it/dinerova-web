# Generador de páginas de contenido

No se publica en la web (las carpetas que empiezan por `_` las ignora GitHub Pages).

- `gen_sueldos.py`: páginas «X € brutos: cuánto es neto» y `sueldos-netos-2026.html`. El cálculo (`calc`) es el mismo que `assets/js/site.js`: si cambia uno, cambia el otro.
- `gen_guias.py`: guías (tramos IRPF, 12 o 14 pagas, deducción salario mínimo), páginas de la app y `guias.html`.
- `layout.py`: cabecera, pie y metadatos comunes (los copia de `calculadora-sueldo-neto.html`).

Uso: `cd _generador && python3 gen_guias.py` (genera también las de sueldos). Después, revisar en el móvil y hacer push.
Cifras de 2026: IRPF de la declaración anual (escala general, soltero, sin hijos, indefinido), Seguridad Social 6,5 %, base máxima 61.214,40 €, deducción de hasta 590,89 € (RDL 5/2026).
