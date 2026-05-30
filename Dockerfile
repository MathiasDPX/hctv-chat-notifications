FROM python:3.12-slim

# desktop-notifier uses D-Bus on Linux to talk to the host's notification daemon
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        dbus \
        libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY main.py logo.webp ./

CMD ["python", "-u", "main.py"]
