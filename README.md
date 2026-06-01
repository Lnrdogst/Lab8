# Lab8 - Event-Driven Architecture: Restaurant & Rewards System

Este proyecto es la solución a la Tarea 8 del curso de Ingeniería de Software.
Implementa una Arquitectura Orientada a Eventos usando Python y RabbitMQ.

## Requisitos

- Python 3.x
- RabbitMQ (Opcional para pruebas unitarias debido a los mocks)

## Estructura

El sistema se compone de dos microservicios principales comunicados mediante colas:

- **Restaurant (Productor)**: Permite registrar cenas y publica un evento en el broker.
- **Rewards (Consumidor)**: Escucha eventos del broker y calcula automáticamente los puntos del cliente, actualiza su cuenta y emite una notificación.

## Cómo ejecutar las pruebas

1. Crear un entorno virtual:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

2. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   ```

3. Ejecutar pruebas con cobertura:
   ```bash
   pytest --cov=. --cov-report=xml --cov-report=term
   ```
   *Se ha logrado una cobertura de pruebas del 100%.*
