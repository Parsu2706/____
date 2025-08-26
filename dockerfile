# Base image 
FROM python:3.9

# Working dir 

WORKDIR /app

# Copy 

COPY . /app


# run 

RUN pip install -r requirements.txt

# Port 

EXPOSE 8501

#Command

CMD ["streamlit" , "run","app.py" , "--server.port=8501" , "--server.address=0.0.0.0"]


