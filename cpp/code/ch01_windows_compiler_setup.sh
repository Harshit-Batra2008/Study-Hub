# Run inside MSYS2 terminal after installing MSYS2:
pacman -Syu
# Re-open MSYS2 from Start menu, then run:
pacman -Su
pacman -S --needed base-devel mingw-w64-x86_64-toolchain

# After adding C:\msys64\mingw64\bin to Windows PATH:
g++ --version
