# Workspace Automation

Scripts para automatizar la documentación y mantenimiento del workspace.

## Regla Permanente

**Cada nueva funcionalidad debe:**
1. Añadir link en Home.vue → sección herramientas
2. Documentar en Readmes.vue

## Scripts

### `auto_document.py`
Añade automáticamente una nueva funcionalidad a Home.vue y Readmes.vue.

```bash
python3 auto_document.py --name "Mi Nueva Funcionalidad" --url "/mi-ruta" --icon "🚀" --description "Descripción"
```

### `sync_readmes.py`
Sincroniza los sistemas documentados con el router y Home.vue.

## Kanban Task

Tarea permanente en el Kanban: `[AUTOMÁTICO] Documentar nuevas funcionalidades` (ID: 31)

Esta tarea nunca debe marcarse como completada.
