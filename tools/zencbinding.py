"""The Zen-C binding: libwgf's C API declared for zc, so every libwgf type, constant, and call
is known to a Zen-C application. It is written into bindings/zenc/wgf.zc by
tools/gen_binding.py, from libwgf's API (bindings/zenc/libwgf-api.json). Standard library only.

The binding is imported by a Zen-C application (`import "wgf.zc"`), which is built against a
staged variant's include/ and library. Every public header is included, so the real
declarations are seen by the C compiler. What they hold is declared to zc without emitting
anything that could clash:
  - each kind of handle (wgf_actor_t, wgf_texture_t, ...) as an opaque alias of u32, so one
    kind is refused by zc where another goes, and a literal 0 is accepted for "none";
    wgf_handle_t (any handle) and wgf_color_t as plain aliases. Each is a typedef the C
    compiler accepts again, being the same;
  - a struct (the math values) as a struct with its fields, marked `@crepr` with its C name:
    its fields are known to zc, and only `typedef <name> <name>;` is emitted, a repeat of the
    header's typedef, which C11 accepts. Its fields are the header's, in its order; a wrong
    name fails the C compiler, a wrong type wouldn't, so they are generated, never written;
  - a callback's type (wgf_app_callback_t) as an alias of a function pointer, `fn*(...)`: zc
    checks what is passed for it, and the typedef emitted is the header's, which C accepts
    again;
  - an enum's type as a bare `extern`, and each enum value, and each constant (a number, or a
    macro over a call: WGF_COLOR_RED, WGF_RNG_GLOBAL), as a typed `extern let`, which don't
    emit anything: C has the macro. A flags enum's values
    (libwgf-api.json's "flags": a *_flag_t, combined with or) are u32s, as the calls accepting
    and returning them take an unsigned int: `wgf_window_set_flags(WGF_WINDOW_FLAG_MSAA | WGF_WINDOW_FLAG_VSYNC_OFF)`;
  - under each header's `// ---- wgf_x.h ----` line, the header's overview and its types' doc
    comments, as plain comments: what holds for all of its calls (a material's parameter names
    are wgf_material_t's);
  - each exported call as `extern fn`, its doc comment above it, its types as the header
    spells them. The prototype zc emits is checked by the C compiler against the header's,
    so a type mapped wrong by the generator fails the build;
  - each `static inline` call (the math) and each function-like macro (wgf_log_info) as
    a bare `extern`, which doesn't emit anything: callable, as C defines them.
A parameter named like a Zen-C keyword is given a trailing underscore.

Python, as tools/gen_binding.py is; it is imported by gen_binding.py, whose header says why.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'bindings' / 'zenc' / 'wgf.zc'

# C spellings mapped to Zen-C's: those the headers use (a new one is refused by name)
NUMBERS = {
    'void': 'void', 'bool': 'bool', 'char': 'char', 'float': 'f32', 'double': 'f64',
    'int': 'i32', 'unsigned int': 'u32', 'unsigned char': 'u8', 'size_t': 'usize',
    'int8_t': 'i8', 'uint8_t': 'u8', 'int16_t': 'i16', 'uint16_t': 'u16', 'int32_t': 'i32',
    'uint32_t': 'u32', 'int64_t': 'i64', 'uint64_t': 'u64',
}

# names reserved by Zen-C, which a parameter can't use
KEYWORDS = {
    'alias', 'and', 'as', 'asm', 'assert', 'async', 'await', 'break', 'comptime', 'const', 'continue', 'def',
    'defer', 'do', 'else', 'enum', 'expect', 'extern', 'false', 'fn', 'for', 'if', 'impl', 'import', 'in',
    'include', 'let', 'loop', 'match', 'mut', 'not', 'null', 'opaque', 'or', 'return', 'self', 'sizeof',
    'string', 'struct', 'test', 'trait', 'true', 'type', 'union', 'use', 'volatile', 'while',
}


class ZencError(Exception):
    pass


def zen_type(spelling, api, where):
    """Returns a C type, as the header spells it, in Zen-C: libwgf's own names kept, numbers
    mapped, `const` and pointers preserved."""
    text = spelling.strip()
    const = text.startswith('const ')
    if const:
        text = text[len('const '):].strip()
    stars = text.count('*')
    base = text.replace('*', '').strip()
    if base in api.typedefs or base in api.structs or base in api.enums:
        name = base
    elif base in NUMBERS:
        name = NUMBERS[base]
    else:
        raise ZencError(f"{where}: C type `{spelling}` doesn't have a Zen-C type")
    return ('const ' if const else '') + name + '*' * stars


def doc_lines(doc, indent=''):
    return ''.join(f'{indent}/// {line}'.rstrip() + '\n' for line in doc.strip().splitlines()) if doc.strip() else ''


def param_name(name):
    return name + '_' if name in KEYWORDS else name


def alias_target(spelling, api, where):
    if spelling in api.typedefs:
        return spelling
    if spelling in NUMBERS:
        return NUMBERS[spelling]
    raise ZencError(f"{where}: C typedef target `{spelling}` doesn't have a Zen-C type")


def fn_pointer(spelling, api, where):
    """Returns a C function pointer type, `R (*)(P, ...)`, as Zen-C's `fn*(P, ...) -> R`
    (`fn*`, a C function pointer; `fn` alone is a closure)."""
    head, _, rest = spelling.partition('(*)')
    if not rest.startswith('(') or not rest.endswith(')'):
        raise ZencError(f"{where}: C type `{spelling}` isn't a function pointer zc is given")
    inner = rest[1:-1].strip()
    params = [] if inner in ('', 'void') else [zen_type(p, api, where) for p in inner.split(',')]
    returns = zen_type(head, api, where)
    return f"fn*({', '.join(params)})" + ('' if returns == 'void' else f' -> {returns}')


def write(api, mark):
    """Returns bindings/zenc/wgf.zc's text."""
    out = [f'// {mark}\n',
           '//\n',
           "// libwgf's C API for Zen C (tools/zencbinding.py says how it is declared): `import \"wgf.zc\"`,\n",
           "// built against a staged variant's include/ and library (bindings/zenc/README.md).\n\n"]
    for header in api.headers:
        out.append(f'include <{Path(header).name}>\n')
    out.append('\n// Types: each kind of handle a type of its own, 0 for none; the math values and enums C\'s.\n')
    for name, (target, header) in api.typedefs.items():
        if '(' in target:  # a function pointer (wgf_app_callback_t): checked by zc
            out.append(f'alias {name} = {fn_pointer(target, api, name)};\n')
        elif target == 'wgf_handle_t':  # a kind of handle: its own type to zc, 0 for none
            out.append(f'opaque alias {name} = u32;\n')
        else:
            out.append(f'alias {name} = {alias_target(target, api, name)};\n')
    for name, struct in api.structs.items():  # the math values: fields known to zc
        fields = ' '.join(f"{param_name(f['name'])}: {zen_type(f['type'], api, name)}"
                          + (f"[{f['count']}]" if f.get('count') else '') + ';' for f in struct['fields'])
        out.append(f'@crepr("{name}")\nstruct {name} {{ {fields} }}\n')
    by_header = {}
    for name, enum in api.enums.items():
        by_header.setdefault(enum.header, []).append(('enum', enum.place, name))
    for name, fn in api.functions.items():
        by_header.setdefault(fn.header, []).append(('fn', fn.place, name))
    for name, header in api.macros.items():
        by_header.setdefault(header, []).append(('macro', 1 << 40, name))
    defines = {}
    for name, (ctype, header) in api.constants.items():
        defines.setdefault(header, []).append((name, NUMBERS.get(ctype, ctype)))
    for header in api.headers:
        items = sorted(by_header.get(header, []), key=lambda item: item[1])
        if not items and header not in defines:
            continue
        out.append(f'\n// ---- {Path(header).name} ----\n')
        # the header's own comment, and its types' (a material's parameter table is wgf_material_t's):
        # what holds for all of its calls, as plain comments
        notes = [api.overviews.get(header, '').strip()] + [api.type_docs.get(name, '').strip() for name, (_, h)
                                                            in api.typedefs.items() if h == header]
        for note in filter(None, notes):
            out.append(''.join(f'// {line}'.rstrip() + '\n' for line in note.splitlines()) + '\n')
        for name, kind in defines.get(header, []):
            out.append(f'extern let {name}: {kind};\n')
        for kind, _, name in items:
            if kind == 'enum':
                enum = api.enums[name]
                out.append('\n' + doc_lines(api.type_docs.get(name, '') or enum.doc))
                out.append(f'extern {name};\n')
                for value in enum.values:  # a flag is a u32, combined with | and passed as one
                    out.append(f'extern let {value}: {"u32" if enum.flags else name};\n')
            elif kind == 'macro':
                out.append(f'\n/// C\'s macro {name}(...), as the header defines it.\nextern {name};\n')
            else:
                fn = api.functions[name]
                out.append('\n' + doc_lines(fn.doc))
                if fn.static:  # C sugar, callable as the header defines it
                    out.append(f'extern {name};\n')
                    continue
                if not fn.exported:
                    continue
                if fn.variadic:
                    raise ZencError(f"{name}: a variadic call doesn't have a Zen-C declaration yet")
                params = ', '.join(f'{param_name(p.name)}: {zen_type(p.type, api, name)}' for p in fn.params)
                returns = zen_type(fn.returns, api, name)
                line = f'extern fn {name}({params})' + ('' if returns == 'void' else f' -> {returns}') + ';\n'
                if len(line) > 120:  # one parameter a line
                    inner = ',\n'.join(f'    {param_name(p.name)}: {zen_type(p.type, api, name)}' for p in fn.params)
                    line = f'extern fn {name}(\n{inner}\n)' + ('' if returns == 'void' else f' -> {returns}') + ';\n'
                out.append(line)
    return ''.join(out)


if __name__ == '__main__':
    import argparse
    argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter,
                            epilog='A module imported by the other tools: it doesn\'t run anything.').parse_args()
    raise SystemExit('zencbinding.py: a module imported by the other tools: it doesn\'t run anything')
