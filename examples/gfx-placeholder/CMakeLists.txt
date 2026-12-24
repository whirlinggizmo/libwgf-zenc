# gfx-placeholder: what a texture that failed to load is drawn as, in Zen C. Built by
# libwgf-zenc's cmake/wgf_zenc.cmake (it says what can be set) against the libwgf WGF_HOME names:
#
#   cmake -B build && cmake --build build && ./build/gfx-placeholder
#   emcmake cmake -B build-web && cmake --build build-web       (build-web/gfx-placeholder/, a static folder)
cmake_minimum_required(VERSION 3.21)
project(gfx_placeholder LANGUAGES C)
include("${CMAKE_CURRENT_SOURCE_DIR}/../../cmake/wgf_zenc.cmake")

wgf_zenc_app(gfx-placeholder SOURCES src/main.zc ASSETS assets ANDROID_ID org.libwgf.zenc.gfx_placeholder)
