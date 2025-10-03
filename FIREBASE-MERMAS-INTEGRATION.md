# 🔥 Integración Drug Screening en Firebase Mermas-37cfc

## 📋 Información del Proyecto
- **Firebase Project:** mermas-37cfc
- **GitHub Repo:** https://github.com/rabermudezg13/drugscreening.git
- **URL Final:** https://mermas-37cfc.web.app/drug-screening/

## 🚀 Pasos para Integrar en tu Proyecto Mermas

### 1. 📁 Clonar tu Proyecto Mermas Actual
```bash
# Clona tu proyecto mermas si no lo tienes local
git clone [URL-DE-TU-REPO-MERMAS] mermas-project
cd mermas-project
```

### 2. 🔒 Crear Backup de Seguridad
```bash
# Backup de archivos críticos
cp firebase.json firebase.json.backup
cp functions/main.py functions/main.py.backup
cp functions/requirements.txt functions/requirements.txt.backup
```

### 3. 📥 Descargar Archivos de Drug Screening
```bash
# Clonar el repo de drug screening
git clone https://github.com/rabermudezg13/drugscreening.git temp-drug-screening

# Copiar archivos necesarios
cp temp-drug-screening/mermas-integration-files/drug_screening_module.py functions/
mkdir -p functions/templates/drug-screening
cp -r temp-drug-screening/mermas-integration-files/templates/drug-screening/* functions/templates/drug-screening/

# Limpiar temporal
rm -rf temp-drug-screening
```

### 4. ⚙️ Modificar functions/main.py
Agregar estas líneas en tu `functions/main.py`:

```python
# Al inicio, después de importaciones existentes
from drug_screening_module import setup_drug_screening_routes

# Después de crear la app Flask (app = Flask(__name__))
setup_drug_screening_routes(app)
```

### 5. 📦 Actualizar functions/requirements.txt
Agregar al final:
```
# Drug Screening App dependencies
opencv-python-headless>=4.8.0
easyocr>=1.7.0
numpy<2.0,>=1.24.0
```

### 6. 🔧 Actualizar firebase.json
En la sección `"rewrites"`, agregar ANTES de la regla `"**"`:
```json
{
  "source": "/drug-screening/**",
  "destination": "/drug-screening/index.html"
}
```

### 7. 🔐 Configurar Firebase Storage
En Firebase Console (https://console.firebase.google.com/project/mermas-37cfc):
1. Ve a Storage
2. Habilita Storage si no está habilitado
3. Configura reglas de seguridad:
```javascript
rules_version = '2';
service firebase.storage {
  match /b/{bucket}/o {
    match /drug-screening/{allPaths=**} {
      allow read, write: if true;
    }
    // Mantén tus reglas existentes de mermas aquí
  }
}
```

### 8. 🚀 Desplegar
```bash
# Autenticarse con Firebase
firebase login

# Seleccionar el proyecto correcto
firebase use mermas-37cfc

# Desplegar
firebase deploy --only functions,hosting
```

## 🎯 URLs Finales
- **Mermas (sin cambios):** https://mermas-37cfc.web.app/
- **Drug Screening (nueva):** https://mermas-37cfc.web.app/drug-screening/

## ✅ Verificación
1. Abre https://mermas-37cfc.web.app/ - debe cargar mermas normalmente
2. Abre https://mermas-37cfc.web.app/drug-screening/ - debe cargar la nueva app
3. Prueba subir dos imágenes y verificar la extracción del número

## 🆘 Rollback si hay Problemas
```bash
cp firebase.json.backup firebase.json
cp functions/main.py.backup functions/main.py
cp functions/requirements.txt.backup functions/requirements.txt
rm functions/drug_screening_module.py
rm -rf functions/templates/drug-screening
firebase deploy --only functions,hosting
```

## 📱 Características de la App Integrada
- ✅ OCR para números telefónicos escritos a mano
- ✅ Procesamiento de imágenes con OpenCV
- ✅ Guardado automático en Firebase Storage
- ✅ Interfaz web responsiva en español
- ✅ Completamente aislada del proyecto mermas
- ✅ Sin interferencia con funcionalidades existentes