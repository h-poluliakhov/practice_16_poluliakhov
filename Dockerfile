FROM python:3.12-slim

WORKDIR /

COPY 16_poluliakhov.py /

CMD ["python", "16_poluliakhov.py"]