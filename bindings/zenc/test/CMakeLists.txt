# The binding's test, built as any Zen C application on libwgf is (cmake/wgf_zenc.cmake), so it is
# linked with what libwgf's staged wgf_app.cmake provides for each platform. It is configured, built,
# and run by tools/check.py:
#
#   cmake -S bindings/zenc/test -B <build> -DWGF_HEADLESS=ON && cmake --build <build>   (WGF_HOME set)
cmake_minimum_required(VERSION 3.21)
project(wgf_zenc_binding_test LANGUAGES C)
include("${CMAKE_CURRENT_SOURCE_DIR}/../../../cmake/wgf_zenc.cmake")
wgf_zenc_app(binding_test SOURCES main.zc)
# The network test, run by check.py against wgf-echo, libwgf's test server (net.zc says how).
wgf_zenc_app(net_test SOURCES net.zc)
