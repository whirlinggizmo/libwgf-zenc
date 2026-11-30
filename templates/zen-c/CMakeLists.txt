# @NAME@, a program on libwgf in Zen C, built against a staged libwgf variant by
# libwgf-zenc's cmake/wgf_zenc.cmake, which says how, and what can be set (WGF_OUT, WGF_ZC, ...).
cmake_minimum_required(VERSION 3.21)
project(@NAME@ LANGUAGES C)
set(WGF_ZENC "@WGF_ZENC@" CACHE PATH "The libwgf-zenc this program builds with")
set(WGF_HOME "@WGF_HOME@" CACHE PATH "A libwgf's staged variants (its out/), for WGF_OUT's default")
include("${WGF_ZENC}/cmake/wgf_zenc.cmake")

# main.zc imports app.zc: transpiled again when that changes
wgf_zenc_app(@NAME@ SOURCES src/main.zc DEPENDS src/app.zc ASSETS assets)

# @NAME@-hotreload: src/app.zc hot reloaded by src/main-hotreload.zc, with zc's std/reload.zc
# (its HOT_RELOAD.md). Desktop x86-64 Linux.
option(HOT_RELOAD "Build @NAME@-hotreload, which hot reloads src/app.zc" OFF)
if(HOT_RELOAD AND NOT EMSCRIPTEN)
    wgf_zenc_reload_host(@NAME@-hotreload HOST src/main-hotreload.zc MODULE src/app.zc)
endif()
