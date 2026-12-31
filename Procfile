release: python -c "import models; from database import create_tables; create_tables()"
web: gunicorn -w 2 -k uvicorn.workers.UvicornWorker main:app
