# 🚀 Guía de Despliegue de la Interfaz de Chat LFM2-350M

[中文版本](DEPLOYMENT.md) | [English](DEPLOYMENT_EN.md) | [日本語](DEPLOYMENT_JA.md) | [한국어](DEPLOYMENT_KO.md) | [Français](DEPLOYMENT_FR.md) | **Español**

---

## 📋 Índice
- [Requisitos del Sistema](#requisitos-del-sistema)
- [Inicio Rápido](#inicio-rápido)
- [Instalación Detallada](#instalación-detallada)
- [Opciones de Configuración](#opciones-de-configuración)
- [Solución de Problemas](#solución-de-problemas)
- [Optimización del Rendimiento](#optimización-del-rendimiento)
- [Despliegue en Producción](#despliegue-en-producción)

---

## 🖥️ Requisitos del Sistema

### Requisitos Mínimos
- **SO**: Windows 10+, Linux, macOS
- **Python**: 3.8+
- **RAM**: 4GB
- **Almacenamiento**: 2GB de espacio libre
- **Red**: Para descargar archivos del modelo

### Configuración Recomendada
- **RAM**: 8GB+
- **GPU**: GPU NVIDIA (opcional, para inferencia más rápida)
- **Almacenamiento**: SSD (carga más rápida del modelo)

---

## ⚡ Inicio Rápido

### 1. Clonar Repositorio o Descargar Modelo
```bash
# Método 1: Descargar desde Hugging Face
hf download LiquidAI/LFM2-350M --local-dir LFM2-350M

# Método 2: Clonar con Git
git clone https://huggingface.co/LiquidAI/LFM2-350M
```

### 2. Instalar Dependencias
```bash
pip install torch transformers gradio accelerate
```

### 3. Ejecutar Interfaz
```bash
python gradio_chat.py
```

### 4. Acceder a la Interfaz
Abre tu navegador y visita: http://localhost:7860

---

## 🔧 Instalación Detallada

### Paso 1: Configurar Entorno Python

#### Opción A: Usar Conda (Recomendado)
```bash
# Crear nuevo entorno
conda create -n lfm2-chat python=3.10
conda activate lfm2-chat

# Instalar PyTorch (versión CPU)
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu

# Instalar PyTorch (versión GPU - CUDA 11.8)
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

#### Opción B: Usar Entorno Virtual
```bash
# Crear entorno virtual
python -m venv lfm2-env

# Activar entorno (Windows)
lfm2-env\Scripts\activate

# Activar entorno (Linux/macOS)
source lfm2-env/bin/activate
```

### Paso 2: Instalar Dependencias
```bash
# Dependencias principales
pip install transformers>=4.55.0
pip install gradio>=4.0.0
pip install torch>=2.0.0

# Paquetes de aceleración opcionales
pip install accelerate  # Soporte multi-GPU
pip install flash-attn  # Flash Attention (requiere GPU)
```

### Paso 3: Descargar Modelo
```bash
# Instalar Hugging Face CLI
pip install huggingface_hub

# Descargar modelo
huggingface-cli download LiquidAI/LFM2-350M --local-dir ./
```

### Paso 4: Verificar Instalación
```bash
python -c "import torch; print('PyTorch:', torch.__version__)"
python -c "import transformers; print('Transformers:', transformers.__version__)"
python -c "import gradio; print('Gradio:', gradio.__version__)"
```

---

## ⚙️ Opciones de Configuración

### Variables de Entorno
```bash
# Configurar dispositivo (opcional)
export CUDA_VISIBLE_DEVICES=0  # Usar primera GPU
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True  # Optimización de memoria
```

### Configuración del Modelo
Modificar en `gradio_chat.py`:

```python
# Configuración del dispositivo
device_map = "auto"        # Asignación automática de dispositivo
# device_map = "cpu"       # Forzar uso de CPU
# device_map = "cuda:0"    # Usar GPU específica

# Configuración de precisión
torch_dtype = torch.bfloat16  # Recomendado
# torch_dtype = torch.float16  # Más eficiente en memoria
# torch_dtype = torch.float32  # Mayor precisión

# Mecanismo de atención (requiere GPU compatible)
# attn_implementation = "flash_attention_2"
```

### Configuración de Red
```python
# Modificar en demo.launch() en gradio_chat.py
demo.launch(
    server_name="0.0.0.0",    # Permitir acceso externo
    server_port=7860,         # Número de puerto
    share=True,               # Crear enlace público
    auth=("admin", "pass123") # Añadir autenticación (opcional)
)
```

---

## 🛠️ Solución de Problemas

### Problemas Comunes

#### Problema 1: Falla al Cargar Modelo
```
Error: OSError: [Errno 2] No such file or directory
```
**Solución**:
```bash
# Asegurar que existen los archivos del modelo
ls -la *.safetensors config.json tokenizer.json

# Redescargar modelo
hf download LiquidAI/LFM2-350M --local-dir ./
```

#### Problema 2: Falta de Memoria
```
Error: RuntimeError: CUDA out of memory
```
**Solución**:
```python
# Método 1: Reducir precisión
torch_dtype = torch.float16  # Reemplazar bfloat16

# Método 2: Usar CPU
device_map = "cpu"

# Método 3: Reducir max_tokens
max_tokens = 256  # Reducir desde 512
```

#### Problema 3: Falla al Iniciar Gradio
```
Error: ImportError: No module named 'gradio'
```
**Solución**:
```bash
# Actualizar pip
pip install --upgrade pip

# Reinstalar gradio
pip install gradio>=4.0.0

# Verificar conflictos de versión
pip list | grep gradio
```

---

## 🚀 Optimización del Rendimiento

### 1. Cuantización del Modelo (Opcional)
```python
# Cuantización de 8 bits
from transformers import BitsAndBytesConfig

quantization_config = BitsAndBytesConfig(
    load_in_8bit=True,
    llm_int8_threshold=6.0,
)

model = AutoModelForCausalLM.from_pretrained(
    ".",
    quantization_config=quantization_config,
    device_map="auto"
)
```

### 2. Optimización de Compilación (PyTorch 2.0+)
```python
# Compilar modelo para mejor rendimiento
model = torch.compile(model)
```

### 3. Optimización de Caché
```python
# Habilitar caché KV
model.config.use_cache = True

# Pre-asignar caché
model.generation_config.cache_implementation = "static"
```

---

## 🌐 Despliegue en Producción

### Despliegue con Docker
```dockerfile
# Dockerfile
FROM python:3.10-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 7860

CMD ["python", "gradio_chat.py"]
```

```bash
# Construir y ejecutar
docker build -t lfm2-chat .
docker run -p 7860:7860 lfm2-chat
```

### Proxy Reverso Nginx
```nginx
server {
    listen 80;
    server_name your-domain.com;
    
    location / {
        proxy_pass http://127.0.0.1:7860;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### Gestión de Procesos (Systemd)
```ini
# /etc/systemd/system/lfm2-chat.service
[Unit]
Description=LFM2 Chat Interface
After=network.target

[Service]
Type=simple
User=ubuntu
WorkingDirectory=/home/ubuntu/LFM2-350M
ExecStart=/home/ubuntu/lfm2-env/bin/python gradio_chat.py
Restart=always

[Install]
WantedBy=multi-user.target
```

---

## 📞 Obtener Ayuda

- **Documentación Oficial**: https://huggingface.co/LiquidAI/LFM2-350M
- **Documentación Gradio**: https://gradio.app/docs/
- **Reportar Problemas**: Crear GitHub Issue
- **Comunidad**: Foros de Hugging Face

---

✨ **¡Feliz Chat!**

