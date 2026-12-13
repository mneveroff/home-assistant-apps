FROM python:3.12-slim
RUN pip install --no-cache-dir paho-mqtt==2.1.0
COPY seplos_mqtt.py /app/seplos_mqtt.py
COPY launch.py /app/
CMD ["python3", "-u", "/app/launch.py", "seplos_mqtt.py"]
