# Odoo 18 Custom Module + n8n Automation Demo (Docker)

> **Demostración arquitectónica** de cómo extender **Odoo 18** mediante un módulo personalizado de gestión de postventa/soporte **sin modificar el núcleo (core)**, orquestado con **Docker Compose** e integrado vía webhooks con **n8n** y **PostgreSQL**.

---

## 1. Problema y Enfoque Arquitectónico
Las empresas adoptan ERP como Odoo para cubrir el 80% de sus procesos estándar, pero el 20% restante son reglas operativas propias. Este repositorio muestra las buenas prácticas de extensión empresarial:
- **Cero modificaciones al core de Odoo 18:** toda la lógica vive encapsulada en `addons/postventa_demo/`, permitiendo actualizaciones seguras.
- **Entorno reproducible con Docker Compose:** PostgreSQL 16 + Odoo 18 + n8n en red aislada.
- **Automatización desacoplada con n8n:** recepción de solicitudes externas por webhook, validación de esquema y sincronización limpia hacia Odoo vía JSON-RPC.

## 2. Estructura del Proyecto
```text
odoo18-n8n-automation-demo/
├── addons/
│   └── postventa_demo/
│       ├── __manifest__.py
│       ├── __init__.py
│       └── models/
│           ├── __init__.py
│           └── service_ticket.py   # Modelo personalizado con estados y SLA
├── n8n/
│   └── workflow-sync-demo.json     # Plantilla sanitizada de flujo n8n
├── docker-compose.yml              # Stack local reproducible (sin secretos)
└── README.md
```

## 3. Ejecución Rápida (Local Demo)
```bash
# 1. Crear archivo .env local con credenciales de prueba (no subir a Git)
# POSTGRES_PASSWORD=demo_local_pass

# 2. Levantar servicios
docker compose up -d

# Odoo 18 disponible en: http://localhost:8069
# n8n disponible en:     http://localhost:5678
```

---

> **Nota de confidencialidad:** Módulo y flujo 100% demostrativos con datos sintéticos. No contiene código propietario, credenciales ni información de terceros.
