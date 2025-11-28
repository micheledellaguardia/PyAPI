Sample minimal API in Python

To run:

pip install fastapi uvicorn python-multipart pydantic
uvicorn main:app --reload

Swagger:

http://localhost:8000/docs

To run as Docker container:

docker build -t my-fastapi-app .

docker run -d -p 8000:8000 --name pythonAPI my-fastapi-app
