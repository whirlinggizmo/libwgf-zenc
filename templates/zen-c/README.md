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

It is built against the libwgf the environment variable `WGF_HOME` names: an unpacked release of libwgf, or a libwgf checkout's `dist/`. `WGF_HOME` is read at the first configure and kept in the build folder's cache. The library, `lib/<platform>/<debug|release>`, is selected by libwgf's `cmake/wgf_app.cmake` from the compiler and the build type (`-DCMAKE_BUILD_TYPE=Release`). The headless one is selected with `-DWGF_HEADLESS=ON`. From a checkout, the library is first staged with libwgf's `tools/stage_variant.py <preset>` (`linux-x64-debug`, `wasm32-release`, ...). It is built with the libwgf-zenc `WGF_ZENC` names. What else can be set is described in that libwgf-zenc's `cmake/wgf_zenc.cmake`. With each build, libwgf's `THIRD_PARTY_NOTICES.md` is copied beside the application as `libwgf-THIRD_PARTY_NOTICES.md`, to be shipped with the application.

The Android build requires the Android SDK (`ANDROID_HOME`) with the NDK, build-tools, and platform libwgf pins, and a JDK. They are named in libwgf's `cmake/android.cmake` and `cmake/wgf_apk.cmake`. The APK is signed with a debug key, made once in the user's cache, unless a release key is named: `-DWGF_ANDROID_KEYSTORE=<path> -DWGF_ANDROID_KEY_ALIAS=<alias>` at configure, its passwords read from `WGF_APK_STORE_PASSWORD` (and `WGF_APK_KEY_PASSWORD` where the key's differs). Its version is set by `ANDROID_VERSION_CODE` and `ANDROID_VERSION_NAME` in `CMakeLists.txt` (default 1 and 1.0). It allows landscape only, as the design is (`ANDROID_ORIENTATION` in `CMakeLists.txt`). Its id is `org.libwgf.<name>` until `ANDROID_ID` is set there. Plain http is allowed, in release as in debug, unless `ANDROID_HTTP refuse` is set there. Its log: `adb logcat -s libwgf stdout`. Hot reload is for the desktop.

A native build is flown by an autopilot file, without anyone at it, when `LIBWGF_AUTOPILOT` names one: `autopilot/smoke.autopilot` checks that frames are drawn and that Space reverses the spin, on the probes `src/app.zc` publishes (`wgf_probe_set_value`). On a machine without a display, the headless build is flown: `cmake -B build-headless -DWGF_HEADLESS=ON && cmake --build build-headless && LIBWGF_AUTOPILOT=autopilot/smoke.autopilot ./build-headless/@NAME@`, which logs PASS or FAIL (its `wgf_autopilot:` line) and exits with status 1 on a FAIL. The format is libwgf-zenc's `bindings/zenc/docs/autopilot-files.md`. `src/main.zc` enables the autopilot's runner (`wgf_app_enable_autopilot`) only natively, so the web and Android builds don't carry it.

An 800 by 600 design is set in `src/main.zc` (`wgf_presentation_set`), fitted to any window or screen with bars. The other modes are described in libwgf's `wgf_presentation.h`. Drawing is done in those coordinates, whatever the window's size.

`src/main.zc`, with the `src/app.zc` it imports, is transpiled to C by `zc` at each build (on PATH, or `-DWGF_ZC=<path>`), with libwgf-zenc's binding on its import path (`import "wgf.zc";`). What the binding declares is described in libwgf-zenc's `bindings/zenc/README.md`, and which zc it requires in its `README.md`.

The same paths are provided to zc's language server (`zc lsp`) in `zenc.server.json`, so `wgf.zc` and libwgf's headers (`<WGF_HOME>/include`, as `tools/new.py` found it) are found by an editor.

The web build is served as it is from `build-web/@NAME@/`, by any static server. `tools/serve_web.py` is one, in standard library Python, which emsdk requires anyway. Where it serves is changed with `--port` and `--directory`. It serves on the LAN too, at the address it prints, for a phone or another machine. With `--host 127.0.0.1`, it is restricted to this one. It is run by VS Code's "serve @NAME@-web" task, and by "Launch (web)" before the page is opened in Chrome. A server already on the port is left serving, and the new build is served by it. Its page is `web/index.html`, written from libwgf's the first time the application is built for the web, and the application's to change. `assets/` is copied beside the application at each build, natively and on the web.

## Hot reload

```sh
cmake -B build -DHOT_RELOAD=ON && cmake --build build && ./build/@NAME@-hotreload
```

`@NAME@-hotreload` (desktop x86-64 Linux) runs `src/main-hotreload.zc`, a host that owns the window and all of libwgf. `src/app.zc` is hot reloaded by the host with the `Reloader` of zenc-hotreload's zc. What a reload preserves and refuses is described in that zc's `HOT_RELOAD.md`. The host is built by `zc_reload_host`, from the `ZcReload.cmake` installed with that zc (in `share/zenc/cmake`). Another is named with `-DZENC_CMAKE_DIR=`. When `app.zc` is saved, the running application is switched to it between two frames, and its globals (the actors' handles, the counters) are preserved. `app_init` runs once, so an edit to it is shown at the next start. An edit to `app_frame` is shown at once. After a build error or a crash, the version before is left running. In `@NAME@` itself, and in the web build, `app.zc` is linked through `src/main.zc` as before, without any of this.
