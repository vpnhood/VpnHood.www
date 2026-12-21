#!/usr/bin/env python3
"""Fail the build on a page that uses a part of Bootstrap the site's stylesheet leaves out.

assets/css/bootstrap.scss compiles the parts of Bootstrap the site uses, not all of
it. A class of a part it leaves out (.card, .badge, .form-check, .invalid-feedback)
has none of its own styles, and that is easy to miss: an error state is not on the
first screen, a popover needs a click, a table happens to look right with three
rows. So this looks for such a class on every built page and in our own scripts,
and stops the deploy on one, with the line to add. It reads names, so it can miss
a use: a class a script puts together from pieces, for one.

How it knows, with no second Sass build:

  1. THE PARTS. Every @import of _sass/vendor/bootstrap/bootstrap.scss, its
     _forms.scss and _helpers.scss opened into their own files, less the ones
     assets/css/bootstrap.scss imports.

  2. THEIR CLASSES. The class names a left-out part's Sass file writes (.card,
     .card-body), less those a part that is in writes too (.btn-close, .active).
     A name built with #{...}, such as .alert-#{$state}, counts as its
     beginning: alert-. What a part builds in a mixin's file is listed below by
     hand (MIXED_IN). A class that several parts name is counted to the one that
     opens a rule with it, which is where it is defined.

  3. NOT DEFINED. A class is reported only when no stylesheet of the built site
     defines it. A part that is in defines its classes, and so does a class of
     our own that happens to share a name.

Also reported: a data-bs-toggle, data-bs-ride or data-bs-dismiss that belongs to
a left-out component.

A class our scripts set is read from classList calls, className and class="..."
in assets/js (not vendor/), since no built page carries it.

    python tools/check-bootstrap.py [site_dir]      # default: _site

Exit code 1 and the findings when anything is wrong, 0 and a summary line when
the site is clean.
"""
from __future__ import annotations

import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VENDOR = os.path.join(ROOT, "_sass", "vendor", "bootstrap")
ENTRY = os.path.join(ROOT, "assets", "css", "bootstrap.scss")
ENTRY_NAME = "assets/css/bootstrap.scss"
# Not parts with classes of their own: settings, and the utilities, whose classes
# come out of a map that only Sass can read.
CONFIG = {"mixins/banner", "functions", "variables", "variables-dark", "maps", "mixins",
          "utilities", "utilities/api"}
GROUPS = {"forms": "_forms.scss", "helpers": "_helpers.scss"}
IMPORT = re.compile(r'^\s*@import\s+"([^"]+)"\s*;', re.M)
COMMENT = re.compile(r"/\*.*?\*/|//[^\n]*", re.S)
# .name in a Sass file, not a decimal (.5rem), a module's function (math.div) or a
# state on the same element (&.show); "(#\{)?" tells a name that goes on with #{...}.
SASS_CLASS = re.compile(r"(?<![\w$#{}@&-])\.([a-zA-Z][\w-]*)(#\{)?")
CSS_CLASS = re.compile(r"\.(-?[_a-zA-Z][\w-]*)")
DATA_ATTRS = ("data-bs-toggle", "data-bs-ride", "data-bs-dismiss")
# A page's comments, scripts and styles hold no tags of its own.
NOT_MARKUP = re.compile(r"<!--.*?-->|<(script|style)\b.*?</\1\s*>", re.S | re.I)
# A start tag with its attributes, a value quoted either way or not at all.
TAG = re.compile(r"""<[a-zA-Z][^\s/>]*((?:\s+[^\s=/>]+(?:\s*=\s*(?:"[^"]*"|'[^']*'|[^\s"'=<>`]+))?)*)\s*/?>""")
ATTR = re.compile(r"""([^\s=/>]+)\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'=<>`]+))""")
# What each data-bs-* value needs. Parts that are in need no entry.
DATA_PARTS = {"modal": "modal", "popover": "popover", "carousel": "carousel", "button": "buttons",
              "list": "list-group", "alert": "alert", "toast": "toasts"}
# Classes a part gets from a mixin in mixins/, which its own file does not spell out.
MIXED_IN = {
    "forms/validation": (["was-validated", "is-valid", "is-invalid", "valid-feedback", "invalid-feedback",
                          "valid-tooltip", "invalid-tooltip"], []),
    "tables": ([], ["table-"]),
}
JS_CLASSLIST = re.compile(r"classList\.(?:add|remove|toggle|contains|replace)\(([^)]*)\)")
JS_CLASSNAME = re.compile(r"""className\s*\+?=\s*(['"])(.*?)\1""")
JS_MARKUP = re.compile(r"""class=\\?["']([^"'\\]*)""")
JS_STRING = re.compile(r"""(['"])((?:\\.|(?!\1).)*)\1""")


def read(path):
    return io.open(path, encoding="utf-8", errors="replace").read()


def imports(path):
    return IMPORT.findall(COMMENT.sub("", read(path)))


def opened(names):
    """Import names as part names, a group (forms, helpers) opened into its files."""
    out = []
    for name in names:
        if name in GROUPS:
            out.extend(imports(os.path.join(VENDOR, GROUPS[name])))
        else:
            out.append(name)
    return [n for n in out if n not in CONFIG]


def part_file(part):
    folder, _, name = part.rpartition("/")
    return os.path.join(VENDOR, folder, "_" + name + ".scss")


def parts():
    """(left out, kept): Bootstrap's parts by whether assets/css/bootstrap.scss imports them."""
    every = opened(imports(os.path.join(VENDOR, "bootstrap.scss")))
    prefix = "vendor/bootstrap/"
    mine = [n[len(prefix):] for n in imports(ENTRY) if n.startswith(prefix)]
    if "bootstrap" in mine:             # the whole of it
        return [], every
    kept = set(opened(mine))
    return [p for p in every if p not in kept], [p for p in every if p in kept]


def classes_of(part):
    """({name: weight}, {beginning: weight}) for a part's Sass file. A name that opens a rule
    of its own, at a line's very start, weighs a hundred mentions inside other rules."""
    names, beginnings = {}, {}
    text = COMMENT.sub("", read(part_file(part)))
    for m in SASS_CLASS.finditer(text):
        name, goes_on = m.group(1), m.group(2)
        before = text[text.rfind("\n", 0, m.start()) + 1:m.start()]
        weight = 100 if before == "" else 1
        bucket = beginnings if goes_on else names
        bucket[name] = bucket.get(name, 0) + weight
    extra_names, extra_beginnings = MIXED_IN.get(part, ([], []))
    for name in extra_names:
        names[name] = names.get(name, 0) + 1000
    for name in extra_beginnings:
        beginnings[name] = beginnings.get(name, 0) + 1000
    return names, beginnings


def defined_classes(site):
    out = set()
    for folder, _, files in os.walk(os.path.join(site, "assets", "css")):
        for name in files:
            if name.endswith(".css"):
                out.update(CSS_CLASS.findall(read(os.path.join(folder, name))))
    return out


def attributes(html):
    """(classes, data-bs-* values) of a page's own start tags. Tags, not a search of the text:
    a docs page may show markup as an example, which is text (&lt;div class="card"&gt;) or sits
    in a script, and an attribute may be quoted either way."""
    classes, data = set(), set()
    for tag in TAG.finditer(NOT_MARKUP.sub("", html)):
        for name, double, single, bare in ATTR.findall(tag.group(1)):
            name = name.lower()
            value = double or single or bare
            if name == "class":
                classes.update(value.split())
            elif name in DATA_ATTRS and value:
                data.add((name[len("data-bs-"):], value))
    return classes, data


def page_uses(site):
    """{class: [pages]} and {(attribute, value): [pages]} over every built page."""
    classes, data = {}, {}
    count = 0
    for folder, dirs, files in os.walk(site):
        dirs[:] = [d for d in dirs if not (folder == site and d == "assets")]
        for name in files:
            if not name.endswith(".html"):
                continue
            count += 1
            page = "/" + os.path.relpath(os.path.join(folder, name), site).replace(os.sep, "/")
            page = page[:-len("index.html")] if page.endswith("/index.html") else page
            page_classes, page_data = attributes(read(os.path.join(folder, name)))
            for cls in page_classes:
                classes.setdefault(cls, []).append(page)
            for pair in page_data:
                data.setdefault(pair, []).append(page)
    return classes, data, count


def script_uses():
    """{class: [scripts]} our own scripts set on an element."""
    out = {}
    folder = os.path.join(ROOT, "assets", "js")
    for name in sorted(os.listdir(folder)):
        if not name.endswith(".js") or "bootstrap" in name:
            continue
        js = read(os.path.join(folder, name))
        found = set()
        for args in JS_CLASSLIST.findall(js):
            for _, text in JS_STRING.findall(args):
                found.update(text.split())
        for _, text in JS_CLASSNAME.findall(js):
            found.update(text.split())
        for text in JS_MARKUP.findall(js):
            found.update(text.split())
        for cls in found:
            out.setdefault(cls, []).append("assets/js/" + name)
    return out


def main():
    site = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "_site"))
    if not os.path.isdir(site):
        print("check-bootstrap: %s is not a folder; build the site first" % site)
        return 1
    left_out, kept = parts()
    kept_names, kept_beginnings = set(), set()
    for part in kept:
        own_names, own_beginnings = classes_of(part)
        kept_names.update(own_names)
        kept_beginnings.update(own_beginnings)
    names, beginnings = {}, {}          # class or beginning -> (times written, part)
    for part in left_out:
        own_names, own_beginnings = classes_of(part)
        for n, times in own_names.items():
            if n not in kept_names and times > names.get(n, (0, ""))[0]:
                names[n] = (times, part)
        for b, times in own_beginnings.items():
            if b not in kept_beginnings and b not in kept_names and times > beginnings.get(b, (0, ""))[0]:
                beginnings[b] = (times, part)

    def part_of(cls):
        if cls in names:
            return names[cls][1]
        for b in sorted(beginnings, key=len, reverse=True):
            if cls.startswith(b):
                return beginnings[b][1]
        return None

    defined = defined_classes(site)
    classes, data, pages = page_uses(site)
    used = dict(classes)
    for cls, scripts in script_uses().items():
        used.setdefault(cls, []).extend(scripts)

    findings = []
    for cls in sorted(used):
        part = None if cls in defined else part_of(cls)
        if part:
            where = used[cls]
            findings.append('class "%s", on %d page%s or script%s, the first %s:\n'
                            '    it is of Bootstrap\'s %s, which %s leaves out, and no stylesheet of the site defines it.'
                            % (cls, len(where), "" if len(where) == 1 else "s", "" if len(where) == 1 else "s",
                               where[0], part, ENTRY_NAME))
    left = set(left_out)
    for (attr, value), where in sorted(data.items()):
        part = DATA_PARTS.get(value)
        if part in left:
            findings.append('data-bs-%s="%s", on %d page%s, the first %s:\n'
                            "    it needs Bootstrap's %s, which %s leaves out."
                            % (attr, value, len(where), "" if len(where) == 1 else "s", where[0], part, ENTRY_NAME))

    if findings:
        print("check-bootstrap: %d use%s of a part of Bootstrap that the site's stylesheet leaves out\n"
              % (len(findings), "" if len(findings) == 1 else "s"))
        for f in findings:
            print("  " + f)
        print('\nAdd the part\'s line, @import "vendor/bootstrap/<part>";, to %s at its place in the order of\n'
              "_sass/vendor/bootstrap/bootstrap.scss, or use a class of the site's own. A popover also needs its\n"
              "start in assets/js/main.js." % ENTRY_NAME)
        return 1
    print("bootstrap check passed: %d classes on %d pages and in our scripts, none of the %d parts of Bootstrap "
          "that %s leaves out" % (len(used), pages, len(left_out), ENTRY_NAME))
    return 0


if __name__ == "__main__":
    sys.exit(main())
