# 🚀 Integración Drug Screening en Proyecto Mermas

## ⚠️ IMPORTANTE: Hacer Backup Primero
```bash
# Ve a tu proyecto mermas y ejecuta:
cd /ruta/a/tu/proyecto/mermas
cp firebase.json firebase.json.backup
cp functions/main.py functions/main.py.backup  
cp functions/requirements.txt functions/requirements.txt.backup
```

## 📁 Paso 1: Copiar Archivos
```bash
# Desde tu proyecto mermas, ejecuta:

# 1. Copiar el módulo principal
cp "/Users/rodrigobermudez/Documents/drug screen/mermas-integration-files/drug_screening_module.py" functions/

# 2. Crear y copiar templates
mkdir -p functions/templates/drug-screening
cp "/Users/rodrigobermudez/Documents/drug screen/mermas-integration-files/templates/drug-screening/"* functions/templates/drug-screening/
```

## 📝 Paso 2: Modificar functions/main.py
Agrega estas líneas a tu `functions/main.py` existente:

```python
# Al inicio, después de otras importaciones:
from drug_screening_module import setup_drug_screening_routes

# Después de crear tu app Flask:
setup_drug_screening_routes(app)
```

## 📦 Paso 3: Actualizar requirements.txt
Agrega al final de `functions/requirements.txt`:
```
# Drug Screening App dependencies
opencv-python-headless>=4.8.0
easyocr>=1.7.0
numpy<2.0,>=1.24.0
```

## 🔧 Paso 4: Modificar firebase.json
En tu `firebase.json`, en la sección `"rewrites"`, agrega ANTES de la regla `"**"`:
```json
{
  "source": "/drug-screening/**",
  "destination": "/drug-screening/index.html"
}
```

Ejemplo completo:
```json
{
  "hosting": {
    "public": "public",
    "rewrites": [
      {
        "source": "/drug-screening/**", 
        "destination": "/drug-screening/index.html"
      },
      {
        "source": "**",
        "destination": "/index.html"
      }
    ]
  }
}
```

## 🚀 Paso 5: Desplegar
```bash
firebase deploy --only functions,hosting
```

## 🎉 Resultado
- **Mermas:** `https://tu-proyecto.web.app/` (sin cambios)
- **Drug Screening:** `https://tu-proyecto.web.app/drug-screening/`

## 🔍 Verificar que Todo Funciona
1. Abre `https://tu-proyecto.web.app/` - debe cargar mermas normal
2. Abre `https://tu-proyecto.web.app/drug-screening/` - debe cargar la nueva app
3. Sube dos imágenes de prueba
4. Verifica que extraiga el número telefónico

## 🆘 Si Algo Sale Mal
```bash
# Restaurar backups
cp firebase.json.backup firebase.json
cp functions/main.py.backup functions/main.py
cp functions/requirements.txt.backup functions/requirements.txt
firebase deploy --only functions,hosting
```

## 📋 Checklist Final
- [ ] ✅ Backup creado
- [ ] ✅ Archivos copiados
- [ ] ✅ main.py modificado
- [ ] ✅ requirements.txt actualizado
- [ ] ✅ firebase.json actualizado  
- [ ] ✅ Deploy ejecutado
- [ ] ✅ Ambas apps funcionando