"""Rebuild the SVG family and raster exports with Python 3 and librsvg."""
from pathlib import Path
from subprocess import run

ROOT = Path(__file__).resolve().parent
INK, JADE, ICE = '#142938', '#007d79', '#53d3c4'
COLORS = {'network': '#205675', 'social': '#505789', 'tools': '#006f70', 'play': '#985039'}
SHELL = 'M64 5C110 5 123 18 123 64S110 123 64 123 5 110 5 64 18 5 64 5Z'
# Two identical halves, exchanged by a half turn.
HALF = 'M60 6H69C92 6 111 19 119 39H92C86 32 78 29 68 29H60C39 29 28 41 28 62V82H5V62C5 28 26 6 60 6Z'
# Lettering drawn on a 64-unit cap height, with a 46-unit x-height.
LETTERS = [
    'M32 0C11 0 1 13 1 33S11 66 32 66 63 53 63 33 53 0 32 0ZM32 15C42 15 46 22 46 33S42 51 32 51 18 44 18 33 22 15 32 15Z',
    'M69 19H84V24Q89 17 99 17C112 17 120 27 120 42S112 66 99 66Q90 66 85 60V81H69ZM94 31C81 31 81 53 94 53S107 31 94 31Z',
    'M171 46H139Q141 54 151 54Q158 54 164 49L171 59Q164 66 150 66C133 66 123 57 123 42S133 17 148 17Q174 17 171 46ZM139 37H156Q155 29 148 29Q141 29 139 37Z',
    'M177 19H192V24Q198 17 207 17Q225 17 225 37V65H209V40Q209 31 202 31Q193 31 193 42V65H177Z',
    'M234 1H261Q287 1 287 24Q287 47 261 47H251V65H234ZM251 15V33H260Q270 33 270 24T260 15Z',
    'M324 19H339V65H324V60Q319 66 310 66C297 66 289 56 289 42S297 17 310 17Q319 17 324 24ZM314 31C301 31 301 53 314 53S327 31 314 31Z',
    'M347 1H363V35L378 19H397L378 39L398 65H378L367 49L363 53V65H347Z'
]


def svg(name, body, width=128, height=128):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" fill="none">\n'
            f'  <title>OpenPak{name}</title>\n  {body}\n</svg>\n')


def mark(color=INK, mono=False):
    accent = color if mono else (ICE if color == '#fff' else JADE)
    return (f'<g transform="rotate(-35 64 64)">'
            f'<path fill="{accent}" d="{HALF}"/>'
            f'<path fill="{color}" transform="rotate(180 64 64)" d="{HALF}"/>'
            f'<circle cx="49" cy="64" r="10.5" fill="{accent}"/>'
            f'<circle cx="79" cy="64" r="10.5" fill="{color}"/></g>')


def save(name, content, sizes=()):
    file = ROOT / (name + '.svg')
    file.parent.mkdir(exist_ok=True)
    file.write_text(content)
    for size in sizes:
        run(['rsvg-convert', '-w', str(size), '-o', str(file.with_name(f'{file.stem}-{size}.png')), str(file)], check=True)


# Each symbol uses the same optical centre and stroke. The small corner tab
# is reserved for the family identifier.
PRODUCTS = {
    'network': {
        'app': 'M46 35H70Q78 35 78 43V91Q78 99 70 99H46Q38 99 38 91V43Q38 35 46 35ZM55 86H61',
        'website': 'M88 68A30 30 0 1 1 28 68A30 30 0 1 1 88 68ZM58 38C40 52 40 84 58 98C76 84 76 52 58 38ZM28 68H88',
        'console': 'M46 46H70Q85 46 89 68L92 83Q93 100 74 84L70 84H46L42 84Q23 100 24 83L27 68Q31 46 46 46ZM39 65H51M45 60V70M69 69H69.2M77 62H77.2',
        'node': 'M48 43A9 9 0 1 0 66 43A9 9 0 1 0 48 43M25 88A9 9 0 1 0 43 88A9 9 0 1 0 25 88M71 88A9 9 0 1 0 89 88A9 9 0 1 0 71 88M57 53V66L38 79M57 66L76 79',
    },
    'social': {
        'account': 'M43 50A15 15 0 1 0 73 50A15 15 0 1 0 43 50M30 96Q32 76 58 76T86 96',
        'chat': 'M70 41H47Q27 41 27 61V70Q27 82 39 86V100L58 88H70Q89 88 89 69V60Q89 41 70 41ZM46 65H46.2M59 65H59.2M72 65H72.2',
        'news': 'M75 86V38H29V86Q29 96 39 96H82Q91 96 91 86V55H75M46 55H60M46 68H60M46 81H56',
        'openverse': 'M30 86Q14 39 60 39Q79 39 81 55Q83 77 57 77Q35 77 40 95Q90 107 94 67M47 58H47.2M63 58H63.2',
    },
    'tools': {
        'saves': 'M45 91H40A15 15 0 0 1 38 61A22 22 0 0 1 81 61A15 15 0 0 1 79 91H74M59 96V62M47 74L59 62L71 74',
        'dashboard': 'M31 41H51V61H31ZM65 41H85V61H65ZM31 75H51V95H31ZM65 75H85V95H65Z',
        'status': 'M24 70H40L50 40L65 95L76 64H94',
        'mods': 'M33 39H51A10 10 0 1 1 71 39H78V58A10 10 0 1 1 78 78V96H33V78A10 10 0 1 0 33 58Z',
    },
    'play': {
        'achievements': 'M40 39H76V55Q76 75 58 75T40 55ZM40 48H26Q26 68 44 68M76 48H89Q89 68 72 68M58 76V95M43 95H73',
        'leaderboards': 'M30 94V64H49V94ZM49 94V40H68V94ZM68 94V74H87V94Z',
        'openkart': 'M88 68A30 30 0 1 1 28 68A30 30 0 1 1 88 68ZM29 63L49 66L58 78V97M87 63L67 66L58 78',
        'openmaker': 'M29 86L66 49L79 62L42 99H29ZM55 60L68 73M32 39V53M25 46H39M80 85V97M74 91H86',
        'opensplat': 'M58 36Q59 50 70 55Q93 65 85 84Q76 104 56 95Q26 103 29 79Q28 65 44 55ZM48 74V78M66 74V78',
    },
}

if __name__ == '__main__':
    save('openpak', svg('', mark()), [16, 32, 64, 192, 512, 1024])
    save('openpak-dark', svg('', mark('#fff')))
    for name, color in [('black', '#000'), ('white', '#fff')]:
        save(name, svg('', mark(color, True)), [1024])
    for name, color in [('light', INK), ('dark', '#fff')]:
        lettering = f'<path transform="translate(148 29)" fill="{color}" fill-rule="evenodd" d="{" ".join(LETTERS)}"/>'
        save('lockup-' + name, svg('', mark(color) + '\n  ' + lettering, 548), [1096])
    for group, products in PRODUCTS.items():
        for name, path in products.items():
            body = (f'<defs><linearGradient id="tint" x2="0" y2="1">'
                    f'<stop stop-color="white" stop-opacity=".16"/>'
                    f'<stop offset="1" stop-color="white" stop-opacity="0"/></linearGradient></defs>'
                    f'<path fill="{COLORS[group]}" d="{SHELL}"/>'
                    f'<path fill="url(#tint)" d="{SHELL}"/>\n'
                    f'  <path transform="translate(6 -4)" stroke="white" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round" d="{path}"/>')
            title = 'Open' + name[4:].title() if name.startswith('open') else name.title()
            save('products/' + name, svg(' ' + title, body), [512])
