#!/usr/bin/env python3
"""
Auto Document - Script para documentar automáticamente nuevas funcionalidades
en Home.vue y Readmes.vue

Uso:
    python3 auto_document.py --name "Nombre" --url "/ruta" --icon "🚀" --description "Desc"
"""

import argparse
import os
import re
import sys
from datetime import datetime

WORKSPACE = "/root/.openclaw/workspace/mibimax-app/frontend/src"

def add_to_home_vue(name, url, icon):
    """Añade link a la sección herramientas de Home.vue"""
    home_path = f"{WORKSPACE}/views/Home.vue"
    
    with open(home_path, 'r') as f:
        content = f.read()
    
    new_link = f'''<router-link to="{url}" class="link-card">
        <span class="link-icon">{icon}</span>
        <span class="link-label">{name}</span>
      </router-link>'''
    
    # Find the tools section and add before Ideas
    if f'to="/ideas"' in content and f'to="{url}"' not in content:
        content = content.replace(
            '<router-link to="/ideas" class="link-card">',
            new_link + '\n      <router-link to="/ideas" class="link-card">'
        )
        
        with open(home_path, 'w') as f:
            f.write(content)
        print(f"✅ Añadido a Home.vue: {name}")
        return True
    elif f'to="{url}"' in content:
        print(f"⚠️  Ya existe en Home.vue: {name}")
        return False
    else:
        print(f"❌ No se encontró sección herramientas en Home.vue")
        return False

def add_to_readmes(name, url, icon, description, category='content'):
    """Añade entrada a Readmes.vue"""
    readmes_path = f"{WORKSPACE}/views/Readmes.vue"
    
    today = datetime.now().strftime('%Y-%m-%d')
    
    new_entry = f'''  {{
    id: '{name.lower().replace(' ', '-').replace('_', '-')}',
    icon: '{icon}',
    title: '{name}',
    category: '{category}',
    description: '{description}',
    url: '{url}',
    objective: 'Objetivo de {name}.',
    howItWorks: [
      'Paso 1 del proceso',
      'Paso 2 del proceso'
    ],
    rules: [],
    modifications: [
      {{ date: '{today}', description: 'Creación del sistema' }}
    ],
    tech: ['Vue.js', 'FastAPI', 'PostgreSQL'],
    created: '{today}'
  }}'''
    
    with open(readmes_path, 'r') as f:
        content = f.read()
    
    # Find last entry and add after
    if "created: '20" in content and f'id: \'{name.lower().replace(" ", "-")}\'' not in content:
        # Find position of last tech array closing
        last_tech = content.rfind("tech: [")
        if last_tech != -1:
            # Find the closing of that array
            end = content.find("]", last_tech) + 1
            # Find the closing } of that object
            obj_end = content.find("})", end) + 2
            content = content[:obj_end] + ',\n' + new_entry + content[obj_end:]
        
        with open(readmes_path, 'w') as f:
            f.write(content)
        print(f"✅ Añadido a Readmes.vue: {name}")
        return True
    elif f'id: \'{name.lower().replace(" ", "-")}\'' in content:
        print(f"⚠️  Ya existe en Readmes.vue: {name}")
        return False
    else:
        print(f"❌ No se encontró array de sistemas en Readmes.vue")
        return False

def main():
    parser = argparse.ArgumentParser(description='Auto document new functionality')
    parser.add_argument('--name', required=True, help='Nombre de la funcionalidad')
    parser.add_argument('--url', required=True, help='URL de acceso (ej: /mi-ruta)')
    parser.add_argument('--icon', required=True, help='Icono emoji (ej: 🚀)')
    parser.add_argument('--description', required=True, help='Descripción breve')
    parser.add_argument('--category', default='content', help='Categoría (content, prompts, agents, etc)')
    
    args = parser.parse_args()
    
    print(f"\n📝 Documentando: {args.name}")
    print(f"   URL: {args.url}")
    print(f"   Icon: {args.icon}")
    print("-" * 40)
    
    home_ok = add_to_home_vue(args.name, args.url, args.icon)
    readmes_ok = add_to_readmes(args.name, args.url, args.icon, args.description, args.category)
    
    print("-" * 40)
    if home_ok or readmes_ok:
        print("✅ Documentación completada!")
        print("\n⚠️  Recuerda ejecutar: cd frontend && npm run build")
    else:
        print("ℹ️  La funcionalidad ya estaba documentada")

if __name__ == "__main__":
    main()
