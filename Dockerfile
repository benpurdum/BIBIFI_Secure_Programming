FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PYTHONPATH=/project/src/backend

WORKDIR /project

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/backend/ /project/src/backend/
COPY src/frontend/ /project/src/frontend/

# Copy only the SQL initialization files, not the database.
COPY database/schema.sql database/seed.sql /project/database/

EXPOSE 5000

CMD ["sh", "-c", "python src/backend/init_db.py && python -m flask --app app:app run --host=0.0.0.0 --port=5000"]