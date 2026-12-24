# ui-pinned: libwgf's UI pinned over a 3D world, in Zen C. Built by libwgf-zenc's
# cmake/wgf_zenc.cmake (it says what can be set) against the libwgf WGF_HOME names:
#
#   cmake -B build && cmake --build build && ./build/ui-pinned
#   emcmake cmake -B build-web && cmake --build build-web       (build-web/ui-pinned/, a static folder)
cmake_minimum_required(VERSION 3.21)
project(ui_pinned LANGUAGES C)
include("${CMAKE_CURRENT_SOURCE_DIR}/../../cmake/wgf_zenc.cmake")

wgf_zenc_app(ui-pinned SOURCES src/main.zc ASSETS assets ANDROID_ID org.libwgf.zenc.ui_pinned)
