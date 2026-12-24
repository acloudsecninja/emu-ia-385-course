FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends git \
 && git clone --depth 1 https://github.com/sqlmapproject/sqlmap /opt/sqlmap \
 && apt-get purge -y git && rm -rf /var/lib/apt/lists/*
WORKDIR /opt/sqlmap
ENTRYPOINT ["python", "/opt/sqlmap/sqlmap.py"]
