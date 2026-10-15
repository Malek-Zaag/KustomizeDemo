FROM python:3.15-slim
WORKDIR /app
COPY . /app
RUN pip install flask


EXPOSE 8080
# CMD ["python", "app.py"]
ENTRYPOINT ["python", "app.py"]