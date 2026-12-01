# The binding's test, built as any Zen C application on libwgf is (cmake/wgf_zenc.cmake), so it links
# with what libwgf's staged wgf_app.cmake provides for each platform. tools/check.py configures, builds,
# and runs it:
#
#   cmake -S bindings/zenc/test -B <build> -DWGF_HEADLESS=ON && cmake --build <build>   (WGF_HOME set)
cmake_minimum_required(VERSION 3.21)
project(wgf_zenc_binding_test LANGUAGES C)
include("${CMAKE_CURRENT_SOURCE_DIR}/../../../cmake/wgf_zenc.cmake")
wgf_zenc_app(binding_test SOURCES main.zc)
