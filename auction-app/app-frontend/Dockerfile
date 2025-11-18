# Choose an official Python runtime as a parent image
FROM nginx

# Set the working directory in the container to /auction-app
WORKDIR /usr/share/nginx/html/

# Copy the current directory contents into the container at /app
ADD . /usr/share/nginx/html/

# Install any needed packages specified in requirements.txt
#RUN pip freeze > requirements.txt; echo flask > requirements.txt 
RUN echo "add_header 'Access-Control-Allow-Origin' '*' always;" >> 

# Make port 5000 available to the world outside this container
EXPOSE 80

# Run app.py when the container launches
#CMD ["python3", "main.py"]