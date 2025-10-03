# 🤖 Interfaz de Chat Interactiva LFM2-350M

[English](README_EN.md) | [中文](README_ZH.md) | [日本語](README_JA.md) | [한국어](README_KO.md) | [Français](README_FR.md) | **Español**

![LFM2-350M](https://img.shields.io/badge/Modelo-LFM2--350M-blue)
![Python](https://img.shields.io/badge/Python-3.8+-green)
![Gradio](https://img.shields.io/badge/Interfaz-Gradio-orange)
![License](https://img.shields.io/badge/Licencia-LFM--1.0-red)

---

## 🌟 Características

- **🚀 Inferencia Rápida** - Entrenamiento 3x más rápido, decodificación 2x más rápida en CPU vs Qwen3
- **🌍 Multiidioma** - Soporte para 8 idiomas: ES, EN, ZH, JA, KO, FR, DE, AR
- **💡 Chat Inteligente** - Perfecto para escritura creativa, extracción de datos, tareas RAG
- **⚡ Optimizado para Edge** - Eficiente en CPU/GPU/NPU para despliegue móvil, portátil, vehículo
- **🎨 Interfaz Hermosa** - Interfaz web Gradio moderna con parámetros en tiempo real
- **🔧 Instalación Fácil** - Instalación y despliegue con un clic

---

## 📸 Capturas de Pantalla

### Interfaz Principal de Chat
![Interfaz Chat](https://via.placeholder.com/800x400/1e3a8a/ffffff?text=Interfaz+de+Chat+LFM2-350M)

### Controles de Parámetros
![Parámetros](https://via.placeholder.com/400x600/059669/ffffff?text=Parámetros+en+Tiempo+Real)

---

## 🚀 Inicio Rápido

### 1. Descargar Modelo
```bash
# Usar Hugging Face CLI (recomendado)
hf download LiquidAI/LFM2-350M --local-dir LFM2-350M
cd LFM2-350M

# O clonar con git
git clone https://huggingface.co/LiquidAI/LFM2-350M
cd LFM2-350M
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
Abrir navegador: **http://localhost:7860**

---

## 💬 Ejemplos de Uso

### Conversación Básica
```
Usuario: ¿Qué es la inteligencia artificial?
Asistente: La inteligencia artificial (IA) es una rama de la informática que busca crear máquinas capaces de realizar tareas que típicamente requieren inteligencia humana...
```

### Escritura Creativa
```
Usuario: Escribe un poema corto sobre el otoño
Asistente: Las hojas doradas caen,
Viento fresco susurra,
El tiempo cambia lento,
La naturaleza descansa.
```

### Soporte Multiidioma
```
Usuario: What is machine learning?
Asistente: Machine learning is a subset of artificial intelligence that enables computers to learn...

Usuario: 什么是量子计算？
Asistente: 量子计算是一种基于量子力学原理的计算方式...
```

---

## 🛠️ Características de la Interfaz

### 🎯 Parámetros en Tiempo Real
- **Temperature** (0.1-2.0) - Controlar creatividad
- **Max Tokens** (50-1000) - Longitud de respuesta
- **Min P** (0.01-0.5) - Precisión de salida
- **Repetition Penalty** (1.0-1.5) - Evitar repetición
- **System Prompt** - Personalizar comportamiento de IA

### 🔄 Controles Interactivos
- **Limpiar Historial** - Reiniciar conversación
- **Recargar Modelo** - Actualizar estado del modelo
- **Preguntas de Ejemplo** - Plantillas de inicio rápido
- **Ajustes Predeterminados** - Configuraciones optimizadas

### 📱 Diseño Responsivo
- Burbujas de chat modernas
- Indicadores de escritura en tiempo real
- Interfaz amigable para móviles
- Soporte de tema oscuro/claro

---

## 📊 Información del Modelo

| Propiedad | Valor |
|-----------|--------|
| **Nombre del Modelo** | LiquidAI LFM2-350M |
| **Parámetros** | 354M |
| **Arquitectura** | 16 capas (10 conv + 6 atención) |
| **Longitud de Contexto** | 32,768 tokens |
| **Vocabulario** | 65,536 tokens |
| **Precisión** | bfloat16 |
| **Idiomas** | ES, EN, ZH, JA, KO, FR, DE, AR |

---

## 🎯 Casos de Uso

### 💼 Aplicaciones de Negocio
- **Soporte al Cliente** - Sistemas automatizados de P&R
- **Creación de Contenido** - Copy de marketing, blogs, redes sociales
- **Análisis de Datos** - Extracción de insights de documentos
- **Traducción** - Comunicación multiidioma

### 🎓 Uso Educativo
- **Tutoría** - Asistencia de aprendizaje personalizada
- **Aprendizaje de Idiomas** - Práctica de conversación
- **Investigación** - Síntesis de información
- **Escritura Creativa** - Generación de historias y poemas

### 🔬 Desarrollo e Investigación
- **Sistemas RAG** - Generación aumentada por recuperación
- **Chatbots** - Desarrollo de IA conversacional
- **Despliegue Edge** - Aplicaciones móviles e IoT
- **Fine-tuning** - Adaptación de dominio personalizado

---

## 📋 Requisitos del Sistema

### Requisitos Mínimos
- **SO**: Windows 10+, Linux, macOS
- **Python**: 3.8+
- **RAM**: 4GB
- **Almacenamiento**: 2GB de espacio disponible

### Recomendado
- **RAM**: 8GB+ para mejor rendimiento
- **GPU**: GPU NVIDIA para inferencia más rápida
- **Almacenamiento**: SSD para carga más rápida

---

## 🔧 Configuración

### Variables de Entorno
```bash
# Configuración GPU
export CUDA_VISIBLE_DEVICES=0

# Optimización de memoria
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
```

### Configuración del Modelo
```python
# Opciones de precisión
torch_dtype = torch.bfloat16  # Recomendado
torch_dtype = torch.float16   # Eficiente en memoria
torch_dtype = torch.float32   # Alta precisión

# Opciones de dispositivo
device_map = "auto"    # Asignación automática
device_map = "cpu"     # Solo CPU
device_map = "cuda:0"  # GPU específica
```

---

## 📚 Documentación

- **[Guía de Despliegue](DEPLOYMENT_ES.md)** - Instrucciones completas de instalación
- **[Solución de Problemas](DEPLOYMENT_ES.md#solución-de-problemas)** - Problemas comunes y soluciones
- **[Consejos de Rendimiento](DEPLOYMENT_ES.md#optimización-del-rendimiento)** - Guía de optimización
- **[Despliegue en Producción](DEPLOYMENT_ES.md#despliegue-en-producción)** - Configuración de producción

---

## 🤝 Contribución

¡Las contribuciones son bienvenidas! Así es como puedes ayudar:

1. **🐛 Reportar Errores** - Enviar reportes detallados de problemas
2. **✨ Sugerir Características** - Proponer nuevas funcionalidades
3. **📖 Mejorar Documentación** - Mejorar la documentación
4. **🔧 Enviar PRs** - Mejoras de código y correcciones

### Configuración de Desarrollo
```bash
# Clonar repositorio
git clone <your-fork>
cd LFM2-350M

# Instalar dependencias de desarrollo
pip install -e .[dev]

# Ejecutar pruebas
pytest tests/

# Formatear código
black gradio_chat.py
```

---

## 📄 Licencia

Este proyecto está licenciado bajo **LFM Open License v1.0**. Ver [LICENSE](LICENSE) para detalles.

---

## 🙏 Agradecimientos

- **[Liquid AI](https://www.liquid.ai/)** - Por el increíble modelo LFM2-350M
- **[Hugging Face](https://huggingface.co/)** - Por la librería transformers y hosting de modelos
- **[Gradio](https://gradio.app/)** - Por el hermoso framework de interfaz web
- **Colaboradores de la Comunidad** - Por pruebas y retroalimentación

---

## 📞 Soporte

- **🌐 Sitio Web Oficial**: https://www.liquid.ai/
- **📖 Tarjeta del Modelo**: https://huggingface.co/LiquidAI/LFM2-350M
- **💬 Comunidad**: Discusiones de Hugging Face
- **🐛 Problemas**: GitHub Issues

---

## ⭐ Historial de Estrellas

Si encuentras este proyecto útil, ¡considera darle una estrella!

[![Star History Chart](https://api.star-history.com/svg?repos=your-username/lfm2-chat&type=Date)](https://star-history.com/#your-username/lfm2-chat&Date)

---

**Hecho con ❤️ para la Comunidad de IA**

*¡Experimenta el poder de la IA edge con LFM2-350M!*

