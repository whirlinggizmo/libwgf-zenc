# @NAME@

An application on [libwgf](https://github.com/whirlinggizmo/libwgf), in Zen C.

```sh
cmake -B build && cmake --build build && ./build/@NAME@          # on the desktop
emcmake cmake -B build-web && cmake --build build-web             # for the web: build-web/@NAME@/, a static folder
python3 tools/serve_web.py                                        # and serve it: http://127.0.0.1:8000/
cmake -B build-android -DCMAKE_TOOLCHAIN_FILE="$WGF_HOME/cmake/android.cmake" \
    && cmake --build build-android                                # for Android: build-android/@NAME@.apk
cmake --build build-android --target @NAME@_start                 # installed and started on the phone adb sees
```

It builds against the libwgf the environment variable `WGF_HOME` names: an unpacked release of libwgf, or a libwgf checkout's `dist/`. It's read at the first configure and kept in the build folder's cache. libwgf's `cmake/wgf_app.cmake` picks the library, `lib/<platform>/<debug|release>`, from the compiler and the build type (`-DCMAKE_BUILD_TYPE=Release`); `-DWGF_HEADLESS=ON` picks the headless one. From a checkout, stage it first with libwgf's `tools/stage_variant.py <preset>` (`linux-x64-debug`, `wasm32-release`, ...). It builds with the libwgf-zenc `WGF_ZENC` names, whose `cmake/wgf_zenc.cmake` says what else can be set. Each build copies libwgf's `THIRD_PARTY_NOTICES.md` beside the application as `libwgf-THIRD_PARTY_NOTICES.md`: ship it with the application.

The Android build requires the Android SDK (`ANDROID_HOME`) with the NDK, build-tools, and platform libwgf pins, and a JDK; libwgf's `cmake/android.cmake` and `cmake/wgf_apk.cmake` name them. The APK is signed with a debug key, made once in your user cache. It allows landscape only, as the design is (`ANDROID_ORIENTATION` in `CMakeLists.txt`). Its id is `org.libwgf.<name>` until you set `ANDROID_ID` there. Its log: `adb logcat -s libwgf stdout`. Hot reload is for the desktop.

`src/main.zc` sets an 800 by 600 design, fitted to any window or screen with bars (`wgf_presentation_set`; libwgf's `wgf_presentation.h` has the other modes): draw in those coordinates whatever the window's size.

`src/main.zc`, with the `src/app.zc` it imports, is transpiled to C by `zc` at each build (on PATH, or `-DWGF_ZC=<path>`), with libwgf-zenc's binding on its import path (`import "wgf.zc";`): its `bindings/zenc/README.md` says what it declares, and its `README.md` which zc it needs.

`zenc.server.json` tells zc's language server (`zc lsp`) the same paths, so an editor finds `wgf.zc` and libwgf's headers (`<WGF_HOME>/include`, as `tools/new.py` found it).

The web build serves as it is from `build-web/@NAME@/`, from any static server: `tools/serve_web.py` is one (standard library Python, which emsdk requires anyway; `--port` and `--directory` change where). It serves on the LAN too, at the address it prints, for a phone or another machine; `--host 127.0.0.1` keeps it to this one. VS Code's "serve @NAME@-web" task runs it, as "Launch (web)" does before it opens the page in Chrome. A server already on the port is left serving: it serves the new build. Its page is `web/index.html`, written from libwgf's the first time it builds for the web, and the application's to change. `assets/` is copied beside the application at each build, natively and on the web.

## Hot reload

```sh
cmake -B build -DHOT_RELOAD=ON && cmake --build build && ./build/@NAME@-hotreload
```

`@NAME@-hotreload` (desktop x86-64 Linux) runs `src/main-hotreload.zc`, a host that owns the window and all of libwgf, and hot reloads `src/app.zc` with the `Reloader` of zenc-hotreload's zc (its `HOT_RELOAD.md` has what a reload keeps and refuses), built by `zc_reload_host` from the `ZcReload.cmake` installed with that zc (in `share/zenc/cmake`; `-DZENC_CMAKE_DIR=` names another): save `app.zc` and the running application switches to it between two frames, its globals (the actors' handles, the counters) kept. `app_init` runs once, so an edit to it shows at the next start; `app_frame`'s show at once. A build error or a crash leaves the version before running. `@NAME@` itself, and the web build, link `app.zc` through `src/main.zc` as before, with none of this.
