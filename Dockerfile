FROM python:3.12-slim

WORKDIR /app

COPY . .

CMD ["python", "-m", "src.benchmark.almost_sorted_generator_benchmark"]