# Instrucciones para Desplegar en Firebase

## Opción 1: Agregar al proyecto "mermas" existente (RECOMENDADO)

### Pasos para integrar sin dañar el proyecto mermas:

1. **Copia los archivos a tu proyecto mermas:**
   ```bash
   # Copia la función
   cp -r functions/main.py tu-proyecto-mermas/functions/drug_screening.py
   cp -r functions/templates tu-proyecto-mermas/functions/templates/drug-screening/
   
   # Agrega las dependencias
   cat functions/requirements.txt >> tu-proyecto-mermas/functions/requirements.txt
   ```

2. **Modifica tu firebase.json existente:**
   Agrega estas líneas en la sección "rewrites":
   ```json
   {
     "source": "/drug-screening/**",
     "function": "drugScreeningApp"
   }
   ```

3. **Actualiza tu functions/main.py:**
   ```python
   # Agrega esta importación
   from drug_screening import drugScreeningApp
   ```

4. **Despliega:**
   ```bash
   firebase deploy --only functions,hosting
   ```

## Opción 2: Proyecto Firebase separado

1. **Crear nuevo proyecto:**
   ```bash
   firebase init
   # Selecciona: Functions, Hosting
   # Crea nuevo proyecto o usa uno existente diferente
   ```

2. **Usar los archivos de este directorio:**
   - Copia todo el contenido de `functions/` a tu nuevo proyecto
   - Usa el `firebase.json` incluido

3. **Desplegar:**
   ```bash
   firebase deploy
   ```

## Configuración de Firebase Storage

1. **Habilita Firebase Storage en la consola:**
   - Ve a Firebase Console
   - Selecciona tu proyecto
   - Ve a Storage > Get Started

2. **Configura reglas de seguridad:**
   ```javascript
   rules_version = '2';
   service firebase.storage {
     match /b/{bucket}/o {
       match /drug-screening/{allPaths=**} {
         allow read, write: if true; // Ajusta según tus necesidades de seguridad
       }
     }
   }
   ```

## URLs de acceso después del despliegue:

- **Con proyecto mermas:** `https://tu-proyecto-mermas.web.app/drug-screening/`
- **Proyecto separado:** `https://tu-nuevo-proyecto.web.app/drug-screening/`

## Ventajas de la Opción 1:
- ✅ No afecta el proyecto mermas
- ✅ Comparte recursos de Firebase
- ✅ Una sola facturación
- ✅ Fácil mantenimiento

## Ventajas de la Opción 2:
- ✅ Completamente independiente
- ✅ Diferentes configuraciones de seguridad
- ✅ Facturación separada