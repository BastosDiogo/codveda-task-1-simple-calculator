Objectives:
* Create functions for each operation.
* Take two inputs from the user and allow them to select the desired operation.
* Handle division by zero with appropriate error messages.


How to Use

There are two ways to run this project: locally or using Docker.
I. Run Locally
1-) Clone the repository:
    git clone <repository_url>

2-) Install Poetry and set up a virtual environment:
Create a virtual environment (if not already done):
    python -m venv venv

3-)Activate the virtual environment:
    Windows: venv\Scripts\activate
    Linux/Mac: source venv/bin/activate

4-) Install Poetry:
    pip install poetry

5-) Install project dependencies:
    poetry install

6-) Run the application:
    cd app
    uvicorn main:app --reload

7-) Open in your browser:
    http://localhost:8000


II. Using Docker
1-) Clone the repository:
    git clone <repository_url>

2-) Build the Docker image:
    sudo docker build -t calculator .

3-) Run the Docker container:
    sudo docker run -p 8000:8000 calculator

4-) Open in your browser:
    http://localhost:8000
