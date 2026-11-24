# Asteroids in Zen C on libwgf, with hot reload.
#
#   make run            the game in a window; edit and save src/game/*.zc to reload it
#   make run-headless   the same without a window or GPU (it prints only)
#   make web            the release build for the browser, in out/web/; serve that
#                       folder, e.g. `python3 -m http.server --directory out/web`
#   make clean          removes build/ and out/
#
# src/game/          the game: what reloads on save
# src/main_dev.zc    the development program, which loads and reloads the game
# src/main_release.zc  the release program, the game with its own main
# build/             the C that Zen C generates (intermediate)
# out/               what you run or ship
#
# Needs a staged libwgf (its tools/stage_variant.py) and TinyCC 0.9.28 or later
# (libtcc.h and libtcc.a under TCC_ROOT).

WGF_ROOT ?= $(HOME)/projects/github/whirlinggizmo/libwgf
WGF      := $(WGF_ROOT)/out/linux-x64/release
WGF_HL   := $(WGF_ROOT)/out/linux-x64/release-headless
WGF_WEB  := $(WGF_ROOT)/out/wasm32/release
TCC_ROOT ?= $(HOME)/toolchains/tcc
# The game's assets are libwgf's Asteroids'.
ASSETS   := $(WGF_ROOT)/games/asteroids/assets

GAME_SRCS := $(wildcard src/game/*.zc)

# The generated C leaves some parameters and values unused.
CFLAGS := -O1 -Wall -Wno-unused-parameter -Wno-unused-value -I$(TCC_ROOT)/include
# The whole library, exported, so the reloaded code can call any wgf_ function.
link = -rdynamic -Wl,--whole-archive $(1)/lib/libwgf.a -Wl,--no-whole-archive \
       -L$(TCC_ROOT)/lib -ltcc -lstdc++ -lm -ldl -lpthread -lasound

# ---- the generated C --------------------------------------------------------------------

# The development program. Built by the system compiler, not by tcc.
build/main_dev.c: src/main_dev.zc
	mkdir -p build
	zc transpile src/main_dev.zc -o $@ -q

# The release program: the game and its main. `--cc tcc` only makes the C avoid what tcc
# lacks (__auto_type); every other compiler takes it too.
build/main_release.c: src/main_release.zc $(GAME_SRCS)
	mkdir -p build
	zc transpile src/main_release.zc --cc tcc -o $@ -q

# build/game.c, the game alone, is written by the development program as it runs: at
# its start and on every save.

# ---- the programs -----------------------------------------------------------------------

# Each has the game's assets beside it: libwgf reads them from the program's folder.
out/native/host: build/main_dev.c
	mkdir -p out/native
	$(CC) $(CFLAGS) -DWGF_INCLUDE='"$(WGF)/include"' -I$(WGF)/include build/main_dev.c -o $@ \
	    $(call link,$(WGF)) -lX11 -lXi -lXcursor -lXrandr -lGL
	rm -rf out/native/assets && cp -r $(ASSETS) out/native/assets

out/native_headless/host: build/main_dev.c
	mkdir -p out/native_headless
	$(CC) $(CFLAGS) -DWGF_INCLUDE='"$(WGF_HL)/include"' -I$(WGF_HL)/include build/main_dev.c -o $@ \
	    $(call link,$(WGF_HL))
	rm -rf out/native_headless/assets && cp -r $(ASSETS) out/native_headless/assets

# Linked with only the parts of libwgf the game calls. No host, no libtcc.
web: build/main_release.c
	mkdir -p out/web
	emcc -O2 -DNDEBUG -Wno-unused-value -Wno-parentheses-equality -I$(WGF_WEB)/include \
	    build/main_release.c $(WGF_WEB)/lib/libwgf.a \
	    -sMIN_WEBGL_VERSION=2 -sMAX_WEBGL_VERSION=2 -sALLOW_MEMORY_GROWTH=1 -sSTACK_SIZE=524288 \
	    --closure=1 -sENVIRONMENT=web,worker -o out/web/game.js
	sed 's/@WGF_EXAMPLE@/game/g' $(WGF_ROOT)/examples/c/wgf_page.html > out/web/index.html
	rm -rf out/web/assets && cp -r $(ASSETS) out/web/assets
	@ls -l out/web/game.wasm out/web/game.js

run: out/native/host
	./out/native/host

run-headless: out/native_headless/host
	./out/native_headless/host

clean:
	rm -rf build out

.PHONY: run run-headless web clean
