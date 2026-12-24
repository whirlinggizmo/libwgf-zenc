# gfx-layers: two 3D layers, a weapon's drawn over a world's, in Zen C. Built by libwgf-zenc's
# cmake/wgf_zenc.cmake (it says what can be set) against the libwgf WGF_HOME names:
#
#   cmake -B build && cmake --build build && ./build/gfx-layers
#   emcmake cmake -B build-web && cmake --build build-web       (build-web/gfx-layers/, a static folder)
cmake_minimum_required(VERSION 3.21)
project(gfx_layers LANGUAGES C)
include("${CMAKE_CURRENT_SOURCE_DIR}/../../cmake/wgf_zenc.cmake")

wgf_zenc_app(gfx-layers SOURCES src/main.zc ANDROID_ID org.libwgf.zenc.gfx_layers)
