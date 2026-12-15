FROM python:3.12-slim
RUN pip install --no-cache-dir paho-mqtt==2.1.0 bleak==3.0.2
COPY launch.py seplos_ble.py seplos_mqtt.py bridge.py setup_ui.py picker.py /app/
CMD ["python3", "-u", "/app/launch.py", "bridge.py"]
