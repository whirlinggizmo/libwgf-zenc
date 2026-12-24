# ui-pause: a pause menu, and a health bar over a 2D actor, in Zen C. Built by libwgf-zenc's
# cmake/wgf_zenc.cmake (it says what can be set) against the libwgf WGF_HOME names:
#
#   cmake -B build && cmake --build build && ./build/ui-pause
#   LIBWGF_AUTOPILOT=autopilot/pause.autopilot ./build/ui-pause   (flown by its autopilot)
#   emcmake cmake -B build-web && cmake --build build-web       (build-web/ui-pause/, a static folder)
cmake_minimum_required(VERSION 3.21)
project(ui_pause LANGUAGES C)
include("${CMAKE_CURRENT_SOURCE_DIR}/../../cmake/wgf_zenc.cmake")

wgf_zenc_app(ui-pause SOURCES src/main.zc ANDROID_ID org.libwgf.zenc.ui_pause)
