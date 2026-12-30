# The Blender add-on

From libwgf 0.1.0's `docs/BUILDING.md`, "The Blender add-on", as it is there: a file it names (a tool, another doc) is libwgf's repository's.

`libwgf_export` exports a `.blend` file as a `.glb` that a libwgf game loads, with an action's markers as its clip's events. It requires Blender 4.2 or newer. It is installed from `tools/libwgf_export.zip` of an unpacked libwgf: in Blender, Preferences, Get Extensions, Install from Disk; or from a command:

```sh
blender --command extension install-file -r user_default -e libwgf_export.zip
```

**The panel** is the "libwgf" tab of the 3D view's sidebar (the N key). Its settings are saved in the `.blend`:

| Setting | What it chooses |
| --- | --- |
| File | the `.glb` to write; empty, the `.blend`'s own name beside it |
| Export | the whole scene, the selected objects, or a collection |
| Clips | the actions in use (where there is one armature alone, each action that moves its bones); every action; the NLA tracks; the whole timeline as one clip; or none |
| Events | whose markers are events: Auto is an action's in its clip, and the scene's where the timeline is one clip |
| Textures | the images inside the `.glb`, or outside, in a folder: empty, `textures` beside the `.glb` |
| Deform bones only | leaves out the bones that don't move a mesh |

Check finds problems without writing anything, and Export writes the file after the same checks. Go to selects the object, or shows the action at the frame.

**From a script**, the same export with the same settings. An option replaces a setting for that run alone:

```sh
blender -b crypt.blend --command wgf_export [--out crypt.glb] [--strict] [--check]
        [--clips actions|every|nla|timeline|none] [--events auto|action|scene|none] [--collection NAME]
        [--textures inside|outside] [--folder PATH]
```

`--strict` doesn't write a file where a problem is found, and exits with 1. `--check` finds problems alone.

**Events.** A marker is placed on an action in the Action Editor (Marker, Show Pose Markers), and its name is the event's: a marker `hit` at frame 13 of an action that starts at frame 0, at 30 frames a second, is `hit` at 0.433 s. Each clip starts at 0, whatever its first frame is. In the file they are the clip's custom properties, `event.hit`, which wgf_mesh.h describes at `wgf_mesh_add_animation_event`, and a game pops them by `wgf_model_pop_animation_event`.

**Textures outside.** The `.glb` names its images by paths relative to it, and libwgf loads one texture for the models that name one file, so a character's pieces exported to one folder share theirs. An image is written under its name in Blender: one file for images that are the same, and a number after the second of two that differ, which is reported. The summary states how many files there already were changed, since another model's image of the same name would be too. The folder must be under the game's assets, as the `.glb` is.

**What Check finds:** a marker outside its clip, without a name, there twice, or with letters outside ASCII, which a game reads as codes; an action or a scene's markers left out; an NLA strip that has lost its action; an image that is missing, is at a path of this computer's, or is named with other capitals than its file; a vertex moved by more than four bones; shape keys, which libwgf doesn't read; an object hidden in renders, which is written; and a frame rate with a base other than 1.
