# gfx-blend-space: a blend space and animation events, in Zen C. Built by libwgf-zenc's
# cmake/wgf_zenc.cmake (it says what can be set) against the libwgf WGF_HOME names:
#
#   cmake -B build && cmake --build build && ./build/gfx-blend-space
#   emcmake cmake -B build-web && cmake --build build-web       (build-web/gfx-blend-space/, a static folder)
cmake_minimum_required(VERSION 3.21)
project(gfx_blend_space LANGUAGES C)
include("${CMAKE_CURRENT_SOURCE_DIR}/../../cmake/wgf_zenc.cmake")

wgf_zenc_app(gfx-blend-space SOURCES src/main.zc ASSETS assets ANDROID_ID org.libwgf.zenc.gfx_blend_space)
