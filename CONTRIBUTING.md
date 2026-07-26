# Contribuir al proyecto World Cup Analytics 2026

Gracias por contribuir. Sigue estos pasos para mantener un historial limpio y facilitar las revisiones.

Branching
- Usa el flujo `feature branches`: crea ramas llamadas `feature/<descripción>` desde `develop`.
- `develop` es la rama de integración; `main` es solo para releases estables.

Commits
- Haz commits atómicos (una sola responsabilidad por commit).
- Sigue Conventional Commits: `feat(etl): agregar extracción desde API`, `fix(db): corregir timeout`.

Pull Requests
- Abre PR desde `feature/*` hacia `develop`.
- Incluye una descripción clara de lo que cambiaste, por qué y cómo probarlo.
- Adjunta pantallazos o logs si aplica.

Checklist antes de abrir PR
- [ ] Las pruebas unitarias relevantes pasan (`pytest`).
- [ ] Linter aplicado (`flake8`).
- [ ] No subes archivos sensibles (`.env`, claves privadas). Usa `.env.example`.
- [ ] Actualizaste `README.md` si cambiaste cómo usar el proyecto.

Cómo ejecutar tests y linters
- Activar entorno virtual e instalar dependencias:

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -r requirements.txt
```

- Ejecutar tests:

```bash
pytest
```

- Ejecutar linter (local):

```bash
flake8 .
```

Estilo de código
- Mantén el código legible y documenta funciones complejas con comentarios breves.

Gracias por colaborar — revisaremos tu PR lo antes posible.
