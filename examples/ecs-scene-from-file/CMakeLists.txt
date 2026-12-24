# ecs-scene-from-file: a title and a pause menu, each a scene file, in Zen C. Built by libwgf-zenc's
# cmake/wgf_zenc.cmake (it says what can be set) against the libwgf WGF_HOME names:
#
#   cmake -B build && cmake --build build && ./build/ecs-scene-from-file
#   emcmake cmake -B build-web && cmake --build build-web       (build-web/ecs-scene-from-file/, a static folder)
cmake_minimum_required(VERSION 3.21)
project(ecs_scene_from_file LANGUAGES C)
include("${CMAKE_CURRENT_SOURCE_DIR}/../../cmake/wgf_zenc.cmake")

wgf_zenc_app(ecs-scene-from-file SOURCES src/main.zc ASSETS assets ANDROID_ID org.libwgf.zenc.ecs_scene_from_file)
