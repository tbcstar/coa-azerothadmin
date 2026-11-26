# Regenerate AzerothAdmin/Data/ZoneNames.lua -- the Chinese names shown by the
# teleport page for its zones and subzones.
#
#   py -3 -B tools\gen_zone_names.py
#
# Names come from three places, in this order:
#   1. tools\zone_names_manual.json -- the hand-written ones (towns, raids and CoA
#      spots the client's own DBC never names).  Edit that file, not the Lua.
#   2. tools\area_names.json -- a snapshot of the client's AreaTable.dbc and
#      Map.dbc (English -> simplified Chinese) out of patch-AAS.mpq.
#   3. The suffix/prefix rules below, so "X Entrance" or "[EK]Zone/Town" gets a
#      Chinese name without one hand entry per combination.
# Anything still unknown is printed and left in English in the output.
#
# The table is keyed by the exact English string Data\TeleportTable.lua uses,
# because Commands\Tele.lua and the saved AzerothAdmin.db.char.selectedZone /
# selectedCont keep those keys: only what is displayed is translated, never the
# data or the saved position, and never the ".go xyz" command.
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ADDON = os.path.join(ROOT, 'AzerothAdmin')
TELEPORT = os.path.join(ADDON, 'Data', 'TeleportTable.lua')
OUT = os.path.join(ADDON, 'Data', 'ZoneNames.lua')

CONTINENT_CODES = ['EK_N', 'EK_S', 'K', 'Ou', 'N_A', 'N_H', 'BG',
                   'I_EK', 'I_K', 'I_O', 'I_N', 'OT']

CJK = re.compile('[\u4e00-\u9fff]')

# Display-only decoration, applied after a part has been translated by name.
SUFFIX = [
    (r'^(.+?) - Entrance$',          '{} - 入口'),
    (r'^(.+?) - Outside$',           '{} - 外围'),
    (r'^(.+?) - Inside$',            '{} - 内部'),
    (r'^(.+?) - North Coast$',       '{} - 北岸'),
    (r'^(.+?) - South Coast$',       '{} - 南岸'),
    (r'^(.+?) - North$',             '{} - 北'),
    (r'^(.+?) - South$',             '{} - 南'),
    (r'^(.+?) - East$',              '{} - 东'),
    (r'^(.+?) - West$',              '{} - 西'),
    (r'^(.+?) - Alliance Base$',     '{} - 联盟营地'),
    (r'^(.+?) - Horde Encampment$',  '{} - 部落营地'),
    (r'^(.+?) - Night Elf Village$', '{} - 暗夜精灵村庄'),
    (r'^(.+?) - Undead Base$',       '{} - 亡灵营地'),
    (r'^(.+?) - Nordrassil$',        '{} - 诺达希尔'),
    (r'^(.+?) - Dark Portal$',       '{} - 黑暗之门'),
    (r'^(.+?) - Durnholde Keep$',    '{} - 敦霍尔城堡'),
    (r'^(.+?) - Southshore$',        '{} - 南海镇'),
    (r'^(.+?) - Strahnbrad$',        '{} - 斯坦恩布莱德'),
    (r'^(.+?) - Tarren Mill$',       '{} - 塔伦米尔'),
    (r"^(.+?) - Sapphiron's Lair$",  '{} - 萨菲隆的巢穴'),
    (r'^(.+?) - Alter of storms$',   '{} - 风暴祭坛'),
    (r'^(.+?) Entrance$',            '{}入口'),
    (r'^(.+?) Outside$',             '{}外围'),
    (r'^(.+?) Inside$',              '{}内部'),
    (r'^Outside (.+)$',              '外围{}'),
    (r'^(.+) \(East\)$',             '{}（东）'),
    (r'^(.+) \(West\)$',             '{}（西）'),
    (r'^(.+?) Unfinished Region$',   '{}（未完成区域）'),
    (r'^(.+?) Unfinished Zone$',     '{}（未完成区域）'),
    (r'^Battle - (.+?) - Alliance$', '战场 - {} - 联盟'),
    (r'^Battle - (.+?) - Horde$',    '战场 - {} - 部落'),
    (r'^Battle - (.+?) - BC$',       '战场 - {} - 燃烧的远征'),
    (r'^Arena - (.+?) - BC$',        '竞技场 - {} - 燃烧的远征'),
    (r'^Outdoor PVP - (.+)$',        '户外 PvP - {}'),
]

# Rules whose second capture is not a name but a label kept verbatim
# ("Outside Alterac Valley A" -> 奥特兰克山谷外围 A).
LETTER_RULES = [
    (r'^Outside (.+?) ([AB])$', '{}外围 {}'),
]

BRACKET = re.compile(r'^\[(\w+)\](.+)$')


def norm(s):
    s = s.lower().replace("'", '').replace('\u2019', '')
    s = re.sub(r'[^a-z0-9]+', '', s)
    if s.startswith('the') and len(s) > 3:
        s = s[3:]
    return s


def lev(a, b):
    if a == b:
        return 0
    if abs(len(a) - len(b)) > 2:
        return 9
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


def teleport_names():
    from lupa.lua51 import LuaRuntime

    lua = LuaRuntime(unpack_returned_tuples=True)
    with open(TELEPORT, encoding='utf-8-sig') as fh:
        lua.execute(fh.read())
    get = lua.globals().ReturnTeleportLocations
    zones, subs = set(), set()
    for code in CONTINENT_CODES:
        for zone, subzones in get(code).items():
            zones.add(str(zone))
            for sub in subzones.keys():
                subs.add(str(sub))
    return sorted(zones), sorted(subs)


def main():
    for needed in ('area_names.json', 'zone_names_manual.json'):
        if not os.path.isfile(os.path.join(HERE, needed)):
            raise SystemExit('missing tools/' + needed)
    pool_raw = json.load(open(os.path.join(HERE, 'area_names.json'), encoding='utf-8'))
    manual = json.load(open(os.path.join(HERE, 'zone_names_manual.json'), encoding='utf-8'))

    pool = {}
    for src in (pool_raw.get('map', {}), pool_raw.get('area', {})):
        for en, zh in src.items():
            if en and zh and CJK.search(zh):
                pool[en] = zh
    bynorm = {}
    for en, zh in pool.items():
        bynorm.setdefault(norm(en), zh)

    unresolved = []

    def resolve(name, depth=0):
        if not name:
            return None
        key = name.strip()
        if key in manual:
            return manual[key]
        if key in pool:
            return pool[key]
        flat = norm(key)
        if flat in bynorm:
            return bynorm[flat]
        bracket = BRACKET.match(key)
        if bracket:
            parts = [resolve(p.strip(), depth + 1) for p in bracket.group(2).split('/')]
            if all(parts):
                return ' / '.join(parts)
        if depth < 3:
            for pat, tmpl in LETTER_RULES:
                hit = re.match(pat, key)
                if hit:
                    part = resolve(hit.group(1), depth + 1)
                    if part:
                        return tmpl.format(part, hit.group(2))
                    break
            for pat, tmpl in SUFFIX:
                hit = re.match(pat, key)
                if hit:
                    parts = [resolve(g, depth + 1) if g else None for g in hit.groups()]
                    if all(parts):
                        return tmpl.format(*parts)
                    break
        near = set(pool[en] for en in pool if lev(flat, norm(en)) <= 1)
        if len(near) == 1:
            return near.pop()
        return None

    zones, subs = teleport_names()
    table = {}
    for name in zones + subs:
        zh = resolve(name)
        if zh and zh != name:
            table[name] = zh
        elif zh is None:
            unresolved.append(name)

    out = []
    w = out.append
    w(r'-- 传送页的区域、子区域中文名：由 tools\gen_zone_names.py 生成，别手改这个文件。')
    w('--')
    w(r'-- 键是 Data\TeleportTable.lua 里的英文原名（含 [EK]区域/地点 这类前缀），只用于显示：')
    w('-- 存档里的 selectedZone / selectedCont 仍是英文键，.go xyz 命令也不受影响。')
    w(r'-- 名字来源见 tools\gen_zone_names.py 的说明与 tools\zone_names_manual.json。')
    w('')
    w('local ADDON_NAME = ...')
    w('')
    w('local NAMES = {')
    for en in sorted(table):
        key = en.replace('\\', '\\\\').replace('"', '\\"')
        zh = table[en].replace('\\', '\\\\').replace('"', '\\"')
        w('    ["%s"] = "%s",' % (key, zh))
    w('}')
    w('')
    w('-- 显示用：查不到就原样返回英文，绝不改名、绝不写回存档。')
    w('function ReturnZoneName(english)')
    w('    if not english then')
    w('        return english')
    w('    end')
    w('    return NAMES[english] or english')
    w('end')
    w('')
    with open(OUT, 'w', encoding='utf-8', newline='\r\n') as fh:
        fh.write('\n'.join(out) + '\n')

    print('zones', len(zones), 'subzones', len(subs), '-> entries', len(table))
    print('wrote', OUT, '(%d bytes)' % os.path.getsize(OUT))
    if unresolved:
        print('left in English (%d):' % len(unresolved))
        for name in unresolved:
            print('   ', name)


main()
