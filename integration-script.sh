#!/bin/bash

# Script para integrar Drug Screening App en proyecto Mermas
# Ejecutar desde el directorio del proyecto Mermas

echo "🚀 Integrando Drug Screening App en proyecto Mermas..."

# Verificar que estamos en el directorio correcto
if [ ! -f "firebase.json" ]; then
    echo "❌ Error: No se encontró firebase.json. Asegúrate de estar en el directorio del proyecto Mermas."
    exit 1
fi

echo "✅ Proyecto Firebase detectado"

# Crear backup
echo "📦 Creando backup de archivos..."
cp firebase.json firebase.json.backup
cp functions/main.py functions/main.py.backup
cp functions/requirements.txt functions/requirements.txt.backup
echo "✅ Backup creado"

# Crear directorio para templates de drug screening
mkdir -p functions/templates/drug-screening
echo "✅ Directorio de templates creado"

# Copiar archivos de la app drug screening
echo "📁 Copiando archivos..."
DRUG_SCREEN_PATH="/Users/rodrigobermudez/Documents/drug screen"

# Copiar el módulo de drug screening
cp "$DRUG_SCREEN_PATH/functions/main.py" functions/drug_screening_module.py

# Copiar templates
cp "$DRUG_SCREEN_PATH/functions/templates/"* functions/templates/drug-screening/

echo "✅ Archivos copiados"

# Agregar dependencias
echo "📦 Agregando dependencias..."
echo "" >> functions/requirements.txt
echo "# Drug Screening App dependencies" >> functions/requirements.txt
echo "opencv-python-headless>=4.8.0" >> functions/requirements.txt
echo "easyocr>=1.7.0" >> functions/requirements.txt
echo "numpy<2.0,>=1.24.0" >> functions/requirements.txt

echo "✅ Dependencias agregadas"

echo "🎉 Integración completa!"
echo ""
echo "📝 Próximos pasos:"
echo "1. Modifica functions/main.py para importar la nueva función"
echo "2. Actualiza firebase.json con las nuevas rutas"
echo "3. Ejecuta: firebase deploy --only functions,hosting"
echo ""
echo "🔗 La app estará disponible en: https://tu-proyecto.web.app/drug-screening/"