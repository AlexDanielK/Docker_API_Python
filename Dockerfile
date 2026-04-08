# Setting the base image to Python 3.14 slim version
FROM python:3.14-slim

# Adding metadata to the image
LABEL authors="alexdanielkalaichelvan"

# Set working directory
WORKDIR /app

# Copy the current directory contents into the container at /app
COPY . /app

# Install any needed packages specified in requirements.txt
#RUN pip install --no-cache-dir pytest requests pytest-html
RUN pip install --no-cache-dir -r requirements.txt

# Run pytest when the container launches
CMD ["pytest", "-s", "--html=/app/results/report.html"]