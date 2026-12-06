# @NAME@, an application on libwgf in Zen C, built against the libwgf WGF_HOME names (an environment
# variable: an unpacked release of libwgf, or a libwgf checkout's dist/) by libwgf-zenc's
# cmake/wgf_zenc.cmake, which says how, and what else can be set (WGF_HEADLESS, WGF_ZC, ...).
cmake_minimum_required(VERSION 3.21)
project(@NAME@ LANGUAGES C)
set(WGF_ZENC "@WGF_ZENC@" CACHE PATH "The libwgf-zenc this application is built with")
include("${WGF_ZENC}/cmake/wgf_zenc.cmake")

# main.zc imports app.zc, so main.zc is transpiled again when app.zc changes. On Android,
# build-android/@NAME@.apk is built too, restricted to landscape, as the 800 by 600 design is.
wgf_zenc_app(@NAME@ SOURCES src/main.zc DEPENDS src/app.zc ASSETS assets ANDROID_ORIENTATION landscape)

# @NAME@-hotreload: src/app.zc hot reloaded by src/main-hotreload.zc, with zc's std/reload.zc
# (its HOT_RELOAD.md). Desktop x86-64 Linux.
option(HOT_RELOAD "Build @NAME@-hotreload, which hot reloads src/app.zc" OFF)
if(HOT_RELOAD AND NOT EMSCRIPTEN AND NOT ANDROID)
    wgf_zenc_reload_host(@NAME@-hotreload HOST src/main-hotreload.zc MODULE src/app.zc)
endif()
