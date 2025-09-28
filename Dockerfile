FROM python:3.10

WORKDIR /app
COPY . .

RUN apt-get update && apt-get install -y default-libmysqlclient-dev
RUN pip install -r requirements.txt

EXPOSE 80
EXPOSE 8080

CMD ["python", "manage.py", "runserver" ,"0.0.0.0:80"]

