# wgf_zenc.cmake: Zen C programs on libwgf, built with CMake against a staged libwgf variant.
#
#   include("<libwgf-zenc>/cmake/wgf_zenc.cmake")
#   wgf_zenc_app(<name> SOURCES <main.zc> [DEPENDS <.zc>...] [ASSETS <dir>] [ZC_FLAGS <flag>...])
#   wgf_zenc_reload_host(<name> HOST <host.zc> MODULE <module.zc> [ZC_FLAGS <flag>...])
#
# - wgf_zenc_app: each .zc source is transpiled to C by zc, with this repo's binding on its
#   import path (`import "wgf.zc";`) and the variant's headers on its include path, and the C
#   is built by libwgf's wgf_app() (the variant's share/wgf/cmake/wgf_app.cmake): its system
#   libraries, the web's flags and page, the assets copied beside the program. DEPENDS: the
#   .zc files a source imports, so a change to one transpiles it again.
# - wgf_zenc_reload_host: a desktop program whose MODULE hot reloads while it runs, by its HOST
#   (zc's std/reload.zc), built by zc_reload_host from the ZcReload.cmake installed with zc,
#   with all of libwgf linked in and exported for the module to call. x86-64 Linux (and
#   Windows with an msvcrt MinGW-w64 gcc, MSYS2's MINGW64; untested here yet).
#
# Settings:
#   WGF_OUT       the staged libwgf variant to build against. When unset, it is
#                 <WGF_HOME>/<platform>/<debug|release>[-headless], by the build type.
#   WGF_HOME      a libwgf's staged variants (libwgf's out/), for WGF_OUT's default
#   WGF_HEADLESS  a headless variant: no window or GPU
#   WGF_ZC        the zc (default: zc on PATH). Rob's fork, feat/reload-harness (README.md)
#   ZENC_CMAKE_DIR  where zc's ZcReload.cmake is (default: <zc's bin>/../share/zenc/cmake)

cmake_minimum_required(VERSION 3.21)
get_filename_component(WGF_ZENC_ROOT "${CMAKE_CURRENT_LIST_DIR}/.." ABSOLUTE)

set(WGF_HOME "" CACHE PATH "A libwgf's staged variants (its out/), for WGF_OUT's default")
if(NOT WGF_OUT)
    # (with WGF_OUT given, the staged wgf_app.cmake tells headless from its folder's name)
    option(WGF_HEADLESS "WGF_OUT is a headless variant: no window or GPU" OFF)
    if(NOT WGF_HOME)
        message(FATAL_ERROR "wgf_zenc: set WGF_OUT to a staged libwgf variant, or WGF_HOME to a libwgf's out/")
    endif()
    if(EMSCRIPTEN)
        set(wgf_zenc_platform wasm32)
    elseif(WIN32 AND MSVC)
        set(wgf_zenc_platform windows-x64-msvc)
    elseif(WIN32)
        set(wgf_zenc_platform windows-x64-mingw)
    elseif(APPLE)
        set(wgf_zenc_platform macos-arm64)
    else()
        set(wgf_zenc_platform linux-x64)
    endif()
    if(CMAKE_BUILD_TYPE STREQUAL "Release")
        set(wgf_zenc_variant release)
    else()
        set(wgf_zenc_variant debug)
    endif()
    if(WGF_HEADLESS)
        string(APPEND wgf_zenc_variant -headless)
    endif()
    set(WGF_OUT "${WGF_HOME}/${wgf_zenc_platform}/${wgf_zenc_variant}")
endif()
get_filename_component(WGF_OUT "${WGF_OUT}" ABSOLUTE)
set(WGF_OUT "${WGF_OUT}" CACHE PATH "The staged libwgf variant to build against" FORCE)
if(NOT EXISTS "${WGF_OUT}/share/wgf/cmake/wgf_app.cmake")
    message(FATAL_ERROR "wgf_zenc: ${WGF_OUT} is no staged libwgf variant with share/wgf/cmake/wgf_app.cmake "
                        "(stage one with libwgf's tools/stage_variant.py)")
endif()
include("${WGF_OUT}/share/wgf/cmake/wgf_app.cmake")

set(WGF_ZC "zc" CACHE FILEPATH "The zc .zc sources are transpiled by")
find_program(wgf_zenc_zc "${WGF_ZC}" REQUIRED)
set(WGF_ZENC_BINDING "${WGF_ZENC_ROOT}/bindings/zenc")

# The C of one .zc source, transpiled at build time, into <out>.
function(wgf_zenc_transpile source out)
    cmake_parse_arguments(PARSE_ARGV 2 arg "" "" "DEPENDS;ZC_FLAGS")
    get_filename_component(path "${source}" ABSOLUTE)
    set(deps)
    foreach(d IN LISTS arg_DEPENDS)
        get_filename_component(d "${d}" ABSOLUTE)
        list(APPEND deps "${d}")
    endforeach()
    get_filename_component(dir "${out}" DIRECTORY)
    add_custom_command(OUTPUT "${out}"
                       COMMAND "${CMAKE_COMMAND}" -E make_directory "${dir}"
                       COMMAND "${wgf_zenc_zc}" transpile -q -I "${WGF_OUT}/include" -I "${WGF_ZENC_BINDING}"
                               ${arg_ZC_FLAGS} "${path}" -o "${out}"
                       DEPENDS "${path}" ${deps} "${WGF_ZENC_BINDING}/wgf.zc"
                       WORKING_DIRECTORY "${CMAKE_CURRENT_SOURCE_DIR}"
                       COMMENT "zc: ${source}"
                       VERBATIM)
endfunction()

function(wgf_zenc_app name)
    cmake_parse_arguments(PARSE_ARGV 1 arg "" "ASSETS" "SOURCES;DEPENDS;ZC_FLAGS")
    if(NOT arg_SOURCES)
        message(FATAL_ERROR "wgf_zenc_app(${name}): no SOURCES")
    endif()
    set(sources)
    foreach(source IN LISTS arg_SOURCES)
        if(source MATCHES "\\.zc$")
            get_filename_component(stem "${source}" NAME_WE)
            set(c "${CMAKE_CURRENT_BINARY_DIR}/zc/${name}/${stem}.c")
            wgf_zenc_transpile("${source}" "${c}" DEPENDS ${arg_DEPENDS} ZC_FLAGS ${arg_ZC_FLAGS})
            list(APPEND sources "${c}")
        else()
            list(APPEND sources "${source}")
        endif()
    endforeach()
    if(arg_ASSETS)
        wgf_app(${name} SOURCES ${sources} ASSETS "${arg_ASSETS}")
    else()
        wgf_app(${name} SOURCES ${sources})
    endif()
endfunction()

function(wgf_zenc_reload_host name)
    cmake_parse_arguments(PARSE_ARGV 1 arg "" "HOST;MODULE" "ZC_FLAGS")
    if(EMSCRIPTEN)
        message(FATAL_ERROR "wgf_zenc_reload_host(${name}): hot reload is for the desktop, not the web")
    endif()
    get_filename_component(zc_bin "${wgf_zenc_zc}" DIRECTORY)
    set(ZENC_CMAKE_DIR "${zc_bin}/../share/zenc/cmake" CACHE PATH "Where zc's ZcReload.cmake is")
    if(NOT EXISTS "${ZENC_CMAKE_DIR}/ZcReload.cmake")
        message(FATAL_ERROR "wgf_zenc_reload_host: no ZcReload.cmake in ${ZENC_CMAKE_DIR}: install zc from "
                            "robknopf/zenc's feat/reload-harness (README.md), or set ZENC_CMAKE_DIR")
    endif()
    include("${ZENC_CMAKE_DIR}/ZcReload.cmake")
    zc_reload_host(${name} HOST "${arg_HOST}" MODULE "${arg_MODULE}" ZC "${wgf_zenc_zc}"
                   ZC_FLAGS -I "${WGF_OUT}/include" -I "${WGF_ZENC_BINDING}" ${arg_ZC_FLAGS})
    wgf_link_libwgf(${name})
    # All of libwgf in the host, for the module to call (it links none of it itself). A link
    # option, so before the objects: the archive wgf_link_libwgf adds after them then adds
    # nothing. Its C++ (RmlUi, Jolt) needs libstdc++ once all of it is in.
    target_link_options(${name} PRIVATE "LINKER:--whole-archive,${WGF_OUT}/lib/libwgf.a,--no-whole-archive")
    target_link_libraries(${name} PRIVATE stdc++)
endfunction()
