FROM python:3.13-slim

WORKDIR /app

COPY pyproject.toml .
RUN pip install streamlit --break-system-packages

COPY app.py .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.address=0.0.0.0", "--server.port=8501"]