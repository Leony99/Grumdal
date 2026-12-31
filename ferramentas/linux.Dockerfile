FROM ubuntu:22.04
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends libdbus-1-3 libpython3.10 x11-utils python3-pip python3-tk python3-pil binutils squashfs-tools ca-certificates xvfb xauth libgl1-mesa-dri libgl1 libxrandr2 libxinerama1 libxcursor1 libxi6 libasound2 libxkbcommon0 libfontconfig1 fonts-dejavu-core libvulkan1 mesa-vulkan-drivers && python3 -m pip install pyinstaller==6.16.0
