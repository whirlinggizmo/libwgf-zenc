# wgf_zenc.cmake: Zen C applications on libwgf, built with CMake against a libwgf (WGF_HOME).
#
#   include("<libwgf-zenc>/cmake/wgf_zenc.cmake")
#   wgf_zenc_app(<name> SOURCES <main.zc> [DEPENDS <.zc>...] [ASSETS <dir>] [ZC_FLAGS <flag>...]
#                [ANDROID_ID <id>] [ANDROID_LABEL <text>] [ANDROID_ORIENTATION any|landscape|portrait]
#                [ANDROID_VERSION_CODE <n>] [ANDROID_VERSION_NAME <text>]
#                [ANDROID_KEYSTORE <path> ANDROID_KEY_ALIAS <alias>] [ANDROID_HTTP allow|refuse])
#   wgf_zenc_reload_host(<name> HOST <host.zc> MODULE <module.zc> [DEPENDS <.zc>...] [ZC_FLAGS <flag>...])
#
# - wgf_zenc_app: each .zc source is transpiled to C by zc, with this repo's binding on its
#   import path (`import "wgf.zc";`) and libwgf's headers (WGF_HOME/include) on its include path.
#   The C is built by libwgf's wgf_app() (WGF_HOME/cmake/wgf_app.cmake), which provides its system
#   libraries, the web's flags and page, and the assets copied beside the application. On Android
#   it also provides the APK, <build>/<name>.apk, with a <name>_start target that installs and
#   starts it (the ANDROID_ options are wgf_app's). DEPENDS: the .zc files a source imports, so
#   the source is transpiled again when one of them changes.
# - wgf_zenc_reload_host: a desktop application whose MODULE is hot reloaded by its HOST while it
#   runs (zc's std/reload.zc). It is built by zc_reload_host, from the ZcReload.cmake installed
#   with zc, with all of libwgf linked in and exported for the module to call. The host is
#   transpiled again when the binding (wgf.zc) or one of DEPENDS changes, which zc_reload_host
#   doesn't track (it tracks the host alone). x86-64 Linux (and
#   Windows with an msvcrt MinGW-w64 gcc, MSYS2's MINGW64, which isn't tested here yet).
#
# Settings:
#   WGF_HOME      (an environment variable) the libwgf to build against: an unpacked release of
#                 libwgf, or a libwgf checkout's dist/. Read at the first configure and kept in the
#                 cache, so a build folder stays on the libwgf it was made with, as in libwgf's own
#                 templates/c. The variant, lib/<platform>/<debug|release>[-headless], is selected
#                 by its cmake/wgf_app.cmake from the compiler, CMAKE_BUILD_TYPE, and
#                 WGF_HEADLESS.
#   WGF_HEADLESS  the headless variant: no window or GPU (wgf_app.cmake's)
#   WGF_ZC        the zc (default: zc on PATH): zenc-hotreload's (README.md)
#   ZENC_CMAKE_DIR  where zc's ZcReload.cmake is (default: <zc's bin>/../share/zenc/cmake)

cmake_minimum_required(VERSION 3.21)
get_filename_component(WGF_ZENC_ROOT "${CMAKE_CURRENT_LIST_DIR}/.." ABSOLUTE)

if(DEFINED ENV{WGF_HOME} AND NOT "$ENV{WGF_HOME}" STREQUAL "")
    file(TO_CMAKE_PATH "$ENV{WGF_HOME}" wgf_zenc_home)
    get_filename_component(wgf_zenc_home "${wgf_zenc_home}" ABSOLUTE)
    set(WGF_HOME_USED "${wgf_zenc_home}" CACHE INTERNAL "The libwgf this build was configured with")
endif()
if(NOT WGF_HOME_USED)
    message(FATAL_ERROR "wgf_zenc: set WGF_HOME to an unpacked libwgf (or a libwgf checkout's dist/)")
endif()
if(NOT EXISTS "${WGF_HOME_USED}/cmake/wgf_app.cmake")
    message(FATAL_ERROR "wgf_zenc: WGF_HOME (${WGF_HOME_USED}) isn't a libwgf: it doesn't have cmake/wgf_app.cmake")
endif()
include("${WGF_HOME_USED}/cmake/wgf_app.cmake")
set(WGF_INCLUDE "${WGF_HOME_USED}/include")

set(WGF_ZC "zc" CACHE FILEPATH "The zc .zc sources are transpiled by")
find_program(wgf_zenc_zc "${WGF_ZC}" REQUIRED)
set(WGF_ZENC_BINDING "${WGF_ZENC_ROOT}/bindings/zenc")
# The warnings turned off by zc for its generated C when that C is compiled by zc itself (zc's
# src/utils/cmd.c). The C is correct, but its form draws them, e.g. `if ((a == 3))` and clang's
# -Wparentheses-equality. They are set on the generated C only, never on hand-written C.
set(WGF_ZENC_C_WARNINGS -Wno-parentheses -Wno-unused-value -Wno-unused-variable -Wno-unused-parameter
    -Wno-unused-function -Wno-unused-but-set-variable -Wno-sign-compare -Wno-missing-field-initializers)

# Transpiles one .zc source to C at build time, into <out>.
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
                       COMMAND "${wgf_zenc_zc}" transpile -q -I "${WGF_INCLUDE}" -I "${WGF_ZENC_BINDING}"
                               ${arg_ZC_FLAGS} "${path}" -o "${out}"
                       DEPENDS "${path}" ${deps} "${WGF_ZENC_BINDING}/wgf.zc"
                       WORKING_DIRECTORY "${CMAKE_CURRENT_SOURCE_DIR}"
                       COMMENT "zc: ${source}"
                       VERBATIM)
endfunction()

function(wgf_zenc_app name)
    set(wgf_app_options ASSETS ANDROID_ID ANDROID_LABEL ANDROID_ORIENTATION ANDROID_VERSION_CODE
        ANDROID_VERSION_NAME ANDROID_KEYSTORE ANDROID_KEY_ALIAS ANDROID_HTTP)
    cmake_parse_arguments(PARSE_ARGV 1 arg "" "${wgf_app_options}"
                          "SOURCES;DEPENDS;ZC_FLAGS")
    if(NOT arg_SOURCES)
        message(FATAL_ERROR "wgf_zenc_app(${name}): SOURCES is required")
    endif()
    set(sources)
    foreach(source IN LISTS arg_SOURCES)
        if(source MATCHES "\\.zc$")
            get_filename_component(stem "${source}" NAME_WE)
            set(c "${CMAKE_CURRENT_BINARY_DIR}/zc/${name}/${stem}.c")
            wgf_zenc_transpile("${source}" "${c}" DEPENDS ${arg_DEPENDS} ZC_FLAGS ${arg_ZC_FLAGS})
            if(NOT MSVC)
                set_source_files_properties("${c}" PROPERTIES COMPILE_OPTIONS "${WGF_ZENC_C_WARNINGS}")
            endif()
            list(APPEND sources "${c}")
        else()
            list(APPEND sources "${source}")
        endif()
    endforeach()
    set(options)
    foreach(option IN LISTS wgf_app_options)
        if(arg_${option})
            list(APPEND options ${option} "${arg_${option}}")
        endif()
    endforeach()
    wgf_app(${name} SOURCES ${sources} ${options})
endfunction()

function(wgf_zenc_reload_host name)
    cmake_parse_arguments(PARSE_ARGV 1 arg "" "HOST;MODULE" "DEPENDS;ZC_FLAGS")
    if(EMSCRIPTEN OR ANDROID)
        message(FATAL_ERROR "wgf_zenc_reload_host(${name}): hot reload is for the desktop, not the web or Android")
    endif()
    get_filename_component(zc_bin "${wgf_zenc_zc}" DIRECTORY)
    set(ZENC_CMAKE_DIR "${zc_bin}/../share/zenc/cmake" CACHE PATH "Where zc's ZcReload.cmake is")
    if(NOT EXISTS "${ZENC_CMAKE_DIR}/ZcReload.cmake")
        message(FATAL_ERROR "wgf_zenc_reload_host: ZcReload.cmake isn't in ${ZENC_CMAKE_DIR}: install zc from "
                            "robknopf/zenc-hotreload (README.md), or set ZENC_CMAKE_DIR")
    endif()
    include("${ZENC_CMAKE_DIR}/ZcReload.cmake")
    zc_reload_host(${name} HOST "${arg_HOST}" MODULE "${arg_MODULE}" ZC "${wgf_zenc_zc}"
                   ZC_FLAGS -I "${WGF_INCLUDE}" -I "${WGF_ZENC_BINDING}" ${arg_ZC_FLAGS})
    # the host's C is transpiled again when what it imports changes: the binding, and DEPENDS
    # (zc_reload_host's own rule depends on the host and its paths header alone)
    get_filename_component(host_stem "${arg_HOST}" NAME_WE)
    set(deps "${WGF_ZENC_BINDING}/wgf.zc")
    foreach(d IN LISTS arg_DEPENDS)
        get_filename_component(d "${d}" ABSOLUTE)
        list(APPEND deps "${d}")
    endforeach()
    add_custom_command(OUTPUT "${CMAKE_CURRENT_BINARY_DIR}/zc_reload/${name}/${host_stem}.c" APPEND DEPENDS ${deps})
    wgf_link_libwgf(${name})
    # All of libwgf is linked into the host, for the module to call (the module doesn't link any
    # of it). It is a link option, so it precedes the objects: the archive added after them by
    # wgf_link_libwgf then doesn't add anything. libwgf's C++ (RmlUi, Jolt) requires libstdc++
    # once all of it is linked in. (wgf_lib: the variant's folder, as selected by wgf_app.cmake.)
    target_link_options(${name} PRIVATE "LINKER:--whole-archive,${wgf_lib}/libwgf.a,--no-whole-archive")
    target_link_libraries(${name} PRIVATE stdc++)
    # libwgf's vendored code's notices, shipped with an application, copied beside it as by wgf_app
    add_custom_command(TARGET ${name} POST_BUILD
                       COMMAND "${CMAKE_COMMAND}" -E copy_if_different "${WGF_HOME_USED}/THIRD_PARTY_NOTICES.md"
                               "$<TARGET_FILE_DIR:${name}>/libwgf-THIRD_PARTY_NOTICES.md"
                       VERBATIM)
endfunction()
