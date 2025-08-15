FROM jupyter/scipy-notebook:python-3.8
COPY . /app
WORKDIR /app
RUN pip install -r requirements.txt
CMD ["python", "-m", "streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
