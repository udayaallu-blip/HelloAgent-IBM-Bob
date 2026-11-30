FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY *.py ./

ENV HELLOAGENT_HOST=0.0.0.0
ENV HELLOAGENT_PORT=8080
ENV HELLOAGENT_TRANSPORT=streamable-http
ENV HELLOAGENT_BACKEND=memory

EXPOSE 8080

CMD ["python", "mcp_server.py"]