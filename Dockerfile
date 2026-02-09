FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y default-mysql-client bash

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ src/
COPY scripts/ scripts/

RUN chmod +x scripts/*.sh

CMD ["bash"]

