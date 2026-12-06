# Asteroids in Zen C on libwgf, with hot reload. Built by libwgf-zenc's cmake/wgf_zenc.cmake
# (it says what can be set) against the libwgf WGF_HOME names (an environment variable: a libwgf
# checkout's dist/, or an unpacked release), read at the first configure:
#
#   cmake -B build && cmake --build build
#       build/asteroids-dev   the game in a window, src/game/*.zc reloaded on each save
#       build/asteroids       the release application: the game with its own main, no reloading
#   cmake -B build-headless -DWGF_HEADLESS=ON && cmake --build build-headless
#       the same with no window or GPU (its asteroids-dev is run by reload_playthrough.py)
#   emcmake cmake -B build-web -DCMAKE_BUILD_TYPE=Release && cmake --build build-web
#       the release application for the browser: build-web/asteroids/, a static folder
#   cmake -B build-android -DCMAKE_TOOLCHAIN_FILE=$WGF_HOME/cmake/android.cmake -DCMAKE_BUILD_TYPE=Release
#   cmake --build build-android [--target asteroids_start]
#       the release application for Android (64-bit ARM): build-android/asteroids.apk, packed by
#       libwgf's wgf_app; asteroids_start installs and starts it on the device adb sees. It
#       requires the NDK and SDK libwgf pins ($ANDROID_HOME) and a JDK. By touch: the left half a
#       stick (across steers, up thrusts), the right half fire (src/game/controls.zc).
#
# src/game/          the game: what reloads on save
# src/main_dev.zc    the development application, which loads and reloads the game
# src/main_release.zc  the release application
# assets/, autopilot/  libwgf's Asteroids' (games/asteroids)
cmake_minimum_required(VERSION 3.21)
project(asteroids LANGUAGES C)
include("${CMAKE_CURRENT_SOURCE_DIR}/../../cmake/wgf_zenc.cmake")

file(GLOB game_sources CONFIGURE_DEPENDS "${CMAKE_CURRENT_SOURCE_DIR}/src/game/*.zc")
# `--cc tcc` only keeps the C clear of what tcc doesn't support (__auto_type). That C is accepted
# by every compiler.
wgf_zenc_app(asteroids SOURCES src/main_release.zc DEPENDS ${game_sources} ASSETS assets ZC_FLAGS --cc tcc
              ANDROID_ID org.libwgf.zenc.asteroids ANDROID_LABEL "Asteroids (Zen C)" ANDROID_ORIENTATION landscape)
if(EMSCRIPTEN)
    target_link_options(asteroids PRIVATE -sSTACK_SIZE=524288)
elseif(NOT ANDROID)
    wgf_zenc_reload_host(asteroids-dev HOST src/main_dev.zc MODULE src/game/game.zc)
    # the game's assets are placed beside it too: they are read from the application's folder
    add_dependencies(asteroids-dev asteroids)
endif()
