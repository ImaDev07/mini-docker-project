FROM python:3.12

WORKDIR /app
COPY app.py .

RUN pip install flask

EXPOSE 8123
CMD ["python", "app.py"]
