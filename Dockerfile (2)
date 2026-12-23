FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y --no-install-recommends \
        blender ffmpeg python3 ca-certificates xvfb \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY . /app

# Simple test: render a few frames with Blender (CPU Cycles) and make an MP4.
CMD ["bash", "-lc", "xvfb-run -a blender -b -P render_test.py && ffmpeg -y -framerate 24 -i /app/out/frame_%04d.png -c:v libx264 -pix_fmt yuv420p /app/out/test.mp4 && echo DONE"]
