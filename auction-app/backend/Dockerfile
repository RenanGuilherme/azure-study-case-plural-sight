# Choose an official Python runtime as a parent image
FROM python:3.10.12

# Set the working directory in the container to /auction-app
WORKDIR /auction-app

# Copy the current directory contents into the container at /app
ADD . /auction-app

# Install any needed packages specified in requirements.txt
#RUN pip freeze > requirements.txt; echo flask > requirements.txt 
RUN pip3 install --no-cache-dir -r requirements.txt

# Make port 5000 available to the world outside this container
EXPOSE 5000

# Run app.py when the container launches
CMD ["python3", "main.py"]
