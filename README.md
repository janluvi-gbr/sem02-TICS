# Sistema de Gestión de Inventario — Pipeline CI/CD con GitHub Actions

Proyecto de ejemplo en Python que implementa un pipeline básico de
Integración Continua / Despliegue Continuo (CI/CD) usando **GitHub Actions**.

## Estructura del proyecto

```
inventory-pipeline/
├── .github/
│   └── workflows/
│       └── pipeline.yml      # Definición del pipeline CI/CD
├── tests/
│   └── test_inventory.py     # Pruebas unitarias (pytest)
├── inventory.py               # Lógica de negocio (clases Producto e Inventario)
├── main.py                    # Punto de entrada de la aplicación
├── deploy.sh                  # Script de despliegue simulado
├── requirements.txt           # Dependencias
└── README.md
```

## ¿Qué hace la aplicación?

Un pequeño sistema de inventario con las siguientes operaciones:

- `agregar_producto(nombre, precio, stock)`
- `eliminar_producto(nombre)`
- `actualizar_stock(nombre, cantidad)`
- `productos_con_stock_bajo(umbral)`
- `valor_total_inventario()`

## Cómo correrlo localmente

```bash
# 1. Instalar dependencias
pip install -r requirements.txt

# 2. Ejecutar la aplicación
python main.py

# 3. Ejecutar las pruebas unitarias
pytest tests/ -v

# 4. Simular el despliegue
chmod +x deploy.sh
./deploy.sh
```

## El pipeline de GitHub Actions

El archivo `.github/workflows/pipeline.yml` define **3 jobs encadenados**,
que se ejecutan automáticamente en cada `push` o `pull request` a `main`:

### 1. `build`
- Descarga el código (`actions/checkout`).
- Configura Python (`actions/setup-python`).
- Instala dependencias (`pip install -r requirements.txt`).
- Corre `flake8` para verificar estilo del código.
- Ejecuta `python main.py` como "smoke test" para confirmar que la app arranca sin errores.

### 2. `test` (depende de `build`)
- Vuelve a instalar dependencias (cada job corre en una máquina limpia).
- Ejecuta `pytest tests/ -v`, que corre las 11 pruebas unitarias del módulo `inventory.py`.
- Si alguna prueba falla, el pipeline se detiene aquí y **no** llega a `deploy`.

### 3. `deploy` (depende de `test`)
- Solo se ejecuta si `test` fue exitoso.
- Corre `deploy.sh`, que copia los archivos de la app a una carpeta `staging/`
  y muestra el mensaje `✅ Despliegue exitoso`.
- Sube el contenido de `staging/` como un **artefacto descargable** de GitHub Actions
  (visible en la pestaña "Actions" de tu repo, en la ejecución correspondiente).

```
push/PR a main
      │
      ▼
   [ build ]  → instala deps, lint, corre la app
      │
      ▼
   [ test ]   → corre pytest (11 pruebas)
      │
      ▼
   [ deploy ] → copia archivos a staging/ + imprime "Despliegue exitoso"
```

## Cómo subirlo a GitHub y ver el pipeline correr

```bash
git init
git add .
git commit -m "Pipeline CI/CD: build, test y deploy simulado"
git branch -M main
git remote add origin https://github.com/TU-USUARIO/TU-REPO.git
git push -u origin main
```

Luego entra a tu repositorio en GitHub → pestaña **Actions** → verás la
ejecución del workflow "CI/CD Pipeline - Sistema de Inventario" con los
3 jobs corriendo en secuencia.

## Ideas para extender el ejercicio

- Agregar un job de `lint` separado antes de `build`.
- Usar `matrix` para probar en varias versiones de Python (3.10, 3.11, 3.12).
- Reemplazar el despliegue simulado por uno real (por ejemplo, subir a
  GitHub Pages, un bucket S3, o un servidor vía SSH) usando secretos (`secrets.*`).
- Agregar un badge de estado del pipeline al README:
  `![CI](https://github.com/TU-USUARIO/TU-REPO/actions/workflows/pipeline.yml/badge.svg)`
=======
# sem02-TICS
Experiencia Grupal
>>>>>>> origin/main
