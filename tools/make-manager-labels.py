#!/usr/bin/env python3
"""Write the MANAGER console's labels in each language, for the docs that name them.

The docs name a console label by a placeholder, <b>[manager_settings]</b>, which _includes/copy.html fills from
_data/code.yml: the label in English, as the console shows it in English. The console speaks the site's languages,
so a page in another language shows the label in its own language, from _data/manager_ui/<lang>.json, which this
script writes from the console's own words (VpnHood.Manager.UI's Resource.<lang>.resx and VpnHood.Blazor.Common's
CommonResource.<lang>.resx). A label is the console string whose English is the same text; LABEL_KEYS names it where
several are. A label with no console string (a server's error, POST) stays English in every language, as the console
shows it.

    python tools/make-manager-labels.py [<VpnHood.Manager.UI folder>]          # default: ../VpnHood.Manager.UI
    python tools/make-manager-labels.py [<folder>] --check                     # report files that differ

Run it after the console's words change, and after a manager_* label is added to code.yml.
"""
import html
import json
import os
import re
import sys
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANGUAGES = ['ar', 'de', 'es', 'fa', 'fr', 'hi', 'it', 'pt', 'pt-BR', 'ru', 'tr', 'zh']

# a label whose English is more than one console string: the string the docs mean
LABEL_KEYS = {
    'manager_install': 'Resource.ServerInstall',  # the server page's Install button
    'manager_active': 'Resource.ServerStateActive',
    'manager_disabled': 'Resource.ServerStateDisabled',
    'manager_lost': 'Resource.ServerStateLost',
    'manager_error': 'Resource.ServerStateError',
    'manager_public': 'Resource.VisibilityPublic',
    'manager_private': 'Resource.VisibilityPrivate',
    'manager_enabled': 'CommonResource.IsEnabled',  # the Enabled switch
    'manager_upload': 'Resource.Upload',  # the certificates' Upload, not the shared library's image Upload
    'manager_servers': 'Resource.Servers',  # the left menu's, not the plans' column
    'manager_choose': 'Resource.PlansChoose',  # a plan's
    'manager_add': 'Resource.Add',  # the lists' Add buttons, not a CLOUD server's
    'manager_rent': 'Resource.Rent',  # a CLOUD server's, not the other Add buttons'
    'manager_location': 'Resource.RentLocation',  # the CLOUD servers' filter, not a server's own place
    'manager_save': 'CommonResource.Save',  # a dialog's, the same words as the console's own
    'manager_role': 'CommonResource.Role',  # the team page's, which is the shared library's
    'manager_personalization': 'CommonResource.Personalization',  # the account menu's; its page's title reads the same
    'manager_language': 'CommonResource.Language',  # the account menu's
    'manager_go_premium_code': 'Resource.GoPremiumCode',  # a policy's setting, not the code itself
    'manager_free': 'Resource.SubscriptionTypeFree',  # the plan, not a policy's group
    'manager_policy_users': 'Resource.PolicyUsers',  # the four groups of a policy's settings
    'manager_policy_locations': 'Resource.PolicyLocations',
    'manager_policy_free': 'Resource.PolicyFree',
    'manager_policy_premium': 'Resource.PolicyPremium',
    'manager_try_again': 'Resource.TryAgain',  # the console's own, the same words as the shared library's
}


def read_resx(path):
    return {d.get('name'): d.findtext('value') or '' for d in ET.parse(path).getroot().findall('data')
            if d.get('type') is None and d.get('mimetype') is None}


def read_labels():
    labels = {}
    for line in open(os.path.join(ROOT, '_data', 'code.yml'), encoding='utf-8'):
        m = re.match(r'^(manager_\w+):\s*"(.*)"\s*$', line)
        if m:
            labels[m.group(1)] = html.unescape(m.group(2))
    return labels


def console_files(ui, lang):
    suffix = '' if lang == 'en' else f'.{lang}'
    return {'Resource': os.path.join(ui, 'VpnHood.Manager.UI', f'Resource{suffix}.resx'),
            'CommonResource': os.path.join(ui, 'VpnHood.Blazor.Common', f'CommonResource{suffix}.resx')}


def read_console(ui, lang):
    words = {}
    for name, path in console_files(ui, lang).items():
        words.update({f'{name}.{k}': v for k, v in read_resx(path).items()})
    return words


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    check = '--check' in sys.argv
    ui = args[0] if args else os.path.join(ROOT, '..', 'VpnHood.Manager.UI')
    labels = read_labels()
    english = read_console(ui, 'en')
    by_text = {}
    for key, text in english.items():
        by_text.setdefault(text, []).append(key)

    keys = {}
    for label, text in labels.items():
        found = by_text.get(text, [])
        if label in LABEL_KEYS:
            if LABEL_KEYS[label] not in found:
                sys.exit(f'{label}: {LABEL_KEYS[label]} is not "{text}" in the console')
            keys[label] = LABEL_KEYS[label]
        elif len(found) == 1:
            keys[label] = found[0]
        elif len(found) > 1:
            sys.exit(f'{label}: "{text}" is {", ".join(found)} in the console; name one in LABEL_KEYS')

    differ = []
    for lang in LANGUAGES:
        words = read_console(ui, lang)
        # a string the console has no translation for yet stays English, as the console shows it
        out = {label: html.escape(words.get(key, english[key]), quote=False) for label, key in keys.items()}
        text = json.dumps(out, ensure_ascii=False, indent=2)
        path = os.path.join(ROOT, '_data', 'manager_ui', f'{lang}.json')
        current = open(path, encoding='utf-8').read() if os.path.exists(path) else None
        if current != text:
            differ.append(path)
            if not check:
                os.makedirs(os.path.dirname(path), exist_ok=True)
                with open(path, 'w', encoding='utf-8', newline='\n') as f:
                    f.write(text)
    print(f'{len(keys)} of {len(labels)} labels are the console\'s; the rest stay English')
    for path in differ:
        print(('differs: ' if check else 'wrote: ') + os.path.relpath(path, ROOT))
    if check and differ:
        sys.exit(1)


if __name__ == '__main__':
    main()
