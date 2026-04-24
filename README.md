# TPO2 – Automatización de pruebas y pipeline CI/CD

Sistema de descuentos en Python con tests automatizados usando **pytest** y pipeline de integración continua con **GitHub Actions**.

## Estructura del proyecto

```
TestingApp/
├── app/
│   └── discount_system.py   # Lógica de negocio
├── tests/
│   └── test_discount_system.py  # 13 tests automatizados
├── resources/               # Artefacto: reporte HTML generado por pytest-html
├── .github/
│   └── workflows/
│       └── ci.yml           # Pipeline GitHub Actions
├── main.py                  # Punto de entrada demostrativo
├── pytest.ini               # Configuración de pytest
└── requirements.txt         # Dependencias
```

## Ejecutar localmente

```bash
pip install -r requirements.txt
pytest
```

El reporte HTML se genera en `resources/report.html`.

## Pipeline CI/CD

Se activa automáticamente en cada `push` o `pull request`. Pasos:
1. Checkout del código
2. Setup Python 3.12
3. Instalación de dependencias
4. Ejecución de pytest con reporte HTML
5. Publicación del reporte como artefacto descargable
