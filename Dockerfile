# Start from python
FROM debian:11.0-slim

# Create a working directory
WORKDIR /app

RUN apt-get update
RUN apt-get -y upgrade

#Instalamos Python
RUN apt install -y python3-pip
RUN apt install -y libgl1-mesa-glx
RUN apt-get install -y libglib2.0-0 libsm6 libxrender1 libxext6
RUN apt install -y ffmpeg

COPY requirements.txt requirements.txt

#RUN ln -s /usr/share/pyshared/lsb_release.py /usr/local/lib/python3.9/site-packages/lsb_release.py
RUN pip install -r requirements.txt --extra-index-url=https://piwheels.org/simple

EXPOSE 8100

RUN mkdir videos

# Copy all the files located in the current directory and copies them into the image
COPY . .
CMD ["python3", "poc_opencv_main.py"]
