"""
JAMECA-MART 3D - greybox builder for Unreal Engine 5.
Builds the store, parking lot, back alley and Florence Ave out of basic shapes,
laid out exactly like the phone game's maps (1 tile = 150 cm).

How to run (in the Unreal Editor):
  1. Edit > Plugins > enable "Python Editor Script Plugin" (restart if asked).
  2. File > New Level > "Basic". Save it as /Game/JamecaMart/Maps/Florence.
  3. Tools > Execute Python Script... > pick this file.
Everything lands in the Outliner under the "JamecaMart" folder. Run it again and it
deletes the old greybox first, so it's safe to re-run.
"""
import unreal

T = 150.0          # one map tile in cm
ROWS = {
 "store": [
  "WWWWWWWWWWWW",
  "FFFFFFFFQQKK",
  "............",
  ".aa.bb.cc...",
  ".aa.bb.cc...",
  "............",
  ".dd.ee.ff...",
  ".dd.ee.ff...",
  "............",
  ".......XXRXX",
  ".......X...H",
  "............",
  "NNNDDNNNNNNN"
 ],
 "lot": [
  "TBBBBBBBBBBBBBBT",
  "TBBBBBBBBBBBBBBT",
  "_BBBBBBDDBBBBBB_",
  "_L_____________#",
  "_I,,,,,,,,,,,,,E",
  "_,,,P,,,,,P,,,,E",
  "_,,,p,,,,,p,,,,#",
  "_,,,,,,,,,,,,,,#",
  "_,,,xxx,,,,,,Z,#",
  "T,,,,,,,,,,,,,,T",
  "________________",
  "EEEEEEEEEEEEEEEE"
 ],
 "alley": [
  "GGGGGGGGGG",
  "G;;;;k;;;G",
  "G;;Z;;;;;G",
  "E;;;;;;;;G",
  "E;;;;;;k;G",
  "G;;;;;;;;G",
  "G;k;;;;Z;G",
  "G;;;;;;;;G",
  "G;;;;;;;;G",
  "G;;;;;k;;G",
  "G;;;;;;;;G",
  "GGGGGGGGGG"
 ],
 "ave": [
  "BBBBBBBBBBBBBBBxxxxBBBBB###BBBTT",
  "BBBBBBBBBBBBBBBxxxxBBBBB###BBB##",
  "BBBBBBBBBBBBBBBxxxxBBBBBYYYBBB##",
  "BBdBBBBdBBBBDBBEEEEBBdBBYYYSb_EE",
  "________________________________",
  "________________________________",
  "================================",
  "================================",
  "================================",
  "================================",
  "BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB",
  "BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB"
 ]
}

# where each map sits in the world, in tiles (x right, y down like the phone maps)
LOT = (9, -12)
ORIGIN = {
    'ave':   (0, 0),
    'lot':   LOT,
    'store': (LOT[0] + 4, LOT[1] - 10),   # store door lines up with the lot door
    'alley': (LOT[0] + 16, LOT[1] + 1),   # alley opening lines up with the lot's east edge
}

COLORS = {
    'floor_store': (0.78, 0.74, 0.62), 'wall_store': (0.29, 0.13, 0.22), 'shelf': (0.47, 0.45, 0.54),
    'cooler': (0.55, 0.78, 0.88), 'counter': (0.76, 0.48, 0.24), 'register': (0.27, 0.28, 0.31),
    'slushie': (0.56, 0.25, 0.84), 'coffee': (0.17, 0.17, 0.19), 'hotdog': (0.72, 0.75, 0.78),
    'glass': (0.10, 0.12, 0.25), 'asphalt': (0.23, 0.21, 0.26), 'sidewalk': (0.60, 0.57, 0.62),
    'road': (0.16, 0.15, 0.19), 'pump': (0.85, 0.86, 0.88), 'island': (0.6, 0.57, 0.62),
    'dumpster': (0.18, 0.35, 0.23), 'payphone': (0.3, 0.3, 0.33), 'ice': (0.9, 0.93, 0.96),
    'brick': (0.42, 0.23, 0.20), 'concrete': (0.33, 0.31, 0.36), 'crate': (0.54, 0.42, 0.23),
    'fence': (0.6, 0.63, 0.67), 'building': (0.55, 0.45, 0.38), 'roof': (0.2, 0.17, 0.22),
    'palm_trunk': (0.42, 0.29, 0.17), 'palm_top': (0.12, 0.27, 0.15), 'lowrider': (0.42, 0.12, 0.77),
    'truck': (0.95, 0.94, 0.9), 'bench': (0.42, 0.29, 0.16), 'bus_sign': (0.16, 0.43, 0.69),
    'door': (0.6, 0.63, 0.66), 'grass': (0.25, 0.48, 0.23),
}

eas = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
CUBE = unreal.load_asset('/Engine/BasicShapes/Cube.Cube')
CYL = unreal.load_asset('/Engine/BasicShapes/Cylinder.Cylinder')
SPHERE = unreal.load_asset('/Engine/BasicShapes/Sphere.Sphere')
BASE_MAT = unreal.load_asset('/Engine/BasicShapes/BasicShapeMaterial.BasicShapeMaterial')
MAT_DIR = '/Game/JamecaMart/Greybox/Materials'
_mats = {}


def mat(name):
    """Colored material instance per color name (made once, reused)."""
    if name in _mats:
        return _mats[name]
    path = f'{MAT_DIR}/MI_{name}'
    mi = unreal.load_asset(path) if unreal.EditorAssetLibrary.does_asset_exist(path) else None
    if mi is None:
        tools = unreal.AssetToolsHelpers.get_asset_tools()
        mi = tools.create_asset(f'MI_{name}', MAT_DIR, unreal.MaterialInstanceConstant,
                                unreal.MaterialInstanceConstantFactoryNew())
        unreal.MaterialEditingLibrary.set_material_instance_parent(mi, BASE_MAT)
    r, g, b = COLORS[name]
    unreal.MaterialEditingLibrary.set_material_instance_vector_parameter_value(
        mi, 'Color', unreal.LinearColor(r, g, b, 1.0))
    unreal.EditorAssetLibrary.save_loaded_asset(mi)
    _mats[name] = mi
    return mi


def box(folder, label, color, cx, cy, z, sx, sy, sz, mesh=None, tags=()):
    """Spawn a shape centered at (cx, cy) in cm, sitting on z. Sizes in cm."""
    a = eas.spawn_actor_from_object(mesh or CUBE, unreal.Vector(cx, cy, z + sz / 2.0))
    a.set_actor_scale3d(unreal.Vector(sx / 100.0, sy / 100.0, sz / 100.0))
    a.set_actor_label(label)
    a.set_folder_path(f'JamecaMart/{folder}')
    a.static_mesh_component.set_material(0, mat(color))
    a.tags = [unreal.Name('JM_Greybox')] + [unreal.Name(t) for t in tags]
    return a


def tile_center(m, x, y):
    ox, oy = ORIGIN[m]
    return ((ox + x + 0.5) * T, (oy + y + 0.5) * T)


def tile_box(m, x, y, color, h, inset=0.0, z=0.0, tags=(), label=None):
    cx, cy = tile_center(m, x, y)
    s = T - inset * 2
    return box(m, label or f'{m}_{color}_{x}_{y}', color, cx, cy, z, s, s, h, tags=tags)


def floor(m, color, h=4):
    rows = ROWS[m]
    w, hgt = len(rows[0]), len(rows)
    ox, oy = ORIGIN[m]
    box(m, f'{m}_floor', color, (ox + w / 2.0) * T, (oy + hgt / 2.0) * T, -h, w * T, hgt * T, h)


def palm(m, x, y):
    cx, cy = tile_center(m, x, y)
    box(m, f'{m}_palm_trunk_{x}_{y}', 'palm_trunk', cx, cy, 0, 35, 35, 900, mesh=CYL)
    box(m, f'{m}_palm_top_{x}_{y}', 'palm_top', cx, cy, 850, 320, 320, 120, mesh=SPHERE)


def light(m, x, y, z, intensity, color, radius, label):
    cx, cy = tile_center(m, x, y)
    l = eas.spawn_actor_from_class(unreal.PointLight, unreal.Vector(cx, cy, z))
    l.set_actor_label(label)
    l.set_folder_path(f'JamecaMart/{m}')
    c = l.point_light_component
    c.set_intensity(intensity)
    c.set_light_color(unreal.LinearColor(*color, 1.0))
    c.set_attenuation_radius(radius)
    l.tags = [unreal.Name('JM_Greybox')]


def clear_old():
    n = 0
    for a in eas.get_all_level_actors():
        if unreal.Name('JM_Greybox') in a.tags:
            eas.destroy_actor(a)
            n += 1
    unreal.log(f'JamecaMart: removed {n} old greybox actors')


STORE_H = 400.0


def build_store():
    m = 'store'
    floor(m, 'floor_store')
    for y, row in enumerate(ROWS[m]):
        for x, ch in enumerate(row):
            if ch == 'W':
                tile_box(m, x, y, 'wall_store', STORE_H)
            elif ch == 'N':
                tile_box(m, x, y, 'glass', STORE_H, inset=55, label=f'store_window_{x}')
            elif ch == 'D':
                tile_box(m, x, y, 'door', 30, inset=60, tags=('Door', 'Warp_lot'))
            elif ch == 'F':
                tile_box(m, x, y, 'cooler', 220, tags=('Pickup', 'Pickup_F'))
            elif ch in 'abcdef':
                tile_box(m, x, y, 'shelf', 170, inset=10, tags=('Pickup', f'Pickup_{ch}'))
            elif ch == 'Q':
                tile_box(m, x, y, 'slushie', 160, inset=15, tags=('Pickup', 'Pickup_Q'))
            elif ch == 'K':
                tile_box(m, x, y, 'coffee', 130, inset=15, tags=('Pickup', 'Pickup_K'))
            elif ch == 'X':
                tile_box(m, x, y, 'counter', 100)
            elif ch == 'R':
                tile_box(m, x, y, 'counter', 100)
                tile_box(m, x, y, 'register', 40, inset=45, z=100, tags=('Register',), label='store_register')
            elif ch == 'H':
                tile_box(m, x, y, 'counter', 100)
                tile_box(m, x, y, 'hotdog', 25, inset=30, z=100, tags=('Pickup', 'Pickup_H'), label='store_hotdog_roller')
    w, h = len(ROWS[m][0]), len(ROWS[m])
    ox, oy = ORIGIN[m]
    box(m, 'store_ceiling', 'roof', (ox + w / 2.0) * T, (oy + h / 2.0) * T, STORE_H, w * T, h * T, 20)
    # side walls (the phone map only draws the back and front walls)
    box(m, 'store_wall_west', 'wall_store', ox * T - 10, (oy + h / 2.0) * T, 0, 20, h * T, STORE_H)
    box(m, 'store_wall_east', 'wall_store', (ox + w) * T + 10, (oy + h / 2.0) * T, 0, 20, h * T, STORE_H)
    for (x, y) in [(2, 3), (6, 3), (10, 3), (2, 8), (6, 8), (10, 8), (9, 11)]:
        light(m, x, y, STORE_H - 40, 4000, (0.92, 1.0, 0.95), 900, f'store_fluorescent_{x}_{y}')
    ps = eas.spawn_actor_from_class(unreal.PlayerStart, unreal.Vector(*tile_center(m, 9, 10), 100))
    ps.set_actor_label('PlayerStart_Counter')
    ps.set_folder_path('JamecaMart/store')
    ps.tags = [unreal.Name('JM_Greybox')]


def build_outdoor(m):
    ground = {'ave': 'sidewalk', 'lot': 'asphalt', 'alley': 'concrete'}[m]
    floor(m, ground)
    for y, row in enumerate(ROWS[m]):
        for x, ch in enumerate(row):
            if m == 'lot' and ch in 'BD':
                continue  # the store interior stands here
            if ch == '=':
                tile_box(m, x, y, 'road', 2)
            elif ch == ',' and m == 'ave':
                tile_box(m, x, y, 'asphalt', 2)
            elif ch == 'B':
                tile_box(m, x, y, 'building', 650, tags=('Building',))
                tile_box(m, x, y, 'roof', 20, z=650)
            elif ch == 'd':
                tile_box(m, x, y, 'building', 650, tags=('LockedDoor',))
            elif ch == 'D':
                tile_box(m, x, y, 'door', 30, inset=60, tags=('Door',))
            elif ch == 'T':
                palm(m, x, y)
            elif ch == 'P':
                tile_box(m, x, y, 'pump', 180, inset=45, tags=('Talk', 'Talk_Pump'))
            elif ch == 'p':
                tile_box(m, x, y, 'island', 20, inset=10)
            elif ch == 'L':
                tile_box(m, x, y, 'payphone', 200, inset=50, tags=('Talk', 'Talk_Payphone'))
            elif ch == 'I':
                tile_box(m, x, y, 'ice', 190, inset=20, tags=('Talk', 'Talk_Ice'))
            elif ch == 'Z':
                tile_box(m, x, y, 'dumpster', 150, inset=10, tags=('Loot',))
            elif ch == 'k':
                tile_box(m, x, y, 'crate', 90, inset=35, tags=('Loot',))
            elif ch == 'G':
                tile_box(m, x, y, 'brick', 700)
            elif ch == '#':
                tile_box(m, x, y, 'fence', 220, inset=70)
            elif ch == 'x' and m == 'lot':
                tile_box(m, x, y, 'lowrider', 120, inset=5, tags=('Talk', 'Talk_Lowrider'))
            elif ch == 'Y':
                tile_box(m, x, y, 'truck', 280, tags=('Talk', 'Taco_Truck'))
            elif ch == 'S':
                tile_box(m, x, y, 'bus_sign', 260, inset=65, tags=('BusStop',))
            elif ch == 'b':
                tile_box(m, x, y, 'bench', 50, inset=20)
    lamps = {'ave': [(4, 4), (10, 4), (16, 4), (22, 4), (28, 4)], 'lot': [(3, 9), (12, 9), (8, 3)], 'alley': [(5, 5)]}[m]
    for (x, y) in lamps:
        cx, cy = tile_center(m, x, y)
        box(m, f'{m}_lamppost_{x}_{y}', 'payphone', cx, cy, 0, 20, 20, 650, mesh=CYL)
        light(m, x, y, 640, 9000, (1.0, 0.68, 0.32), 1600, f'{m}_streetlight_{x}_{y}')


def main():
    with unreal.ScopedEditorTransaction('JamecaMart greybox'):
        clear_old()
        build_store()
        for m in ('lot', 'alley', 'ave'):
            build_outdoor(m)
    unreal.log('JamecaMart: greybox built. Hit Play and walk from the counter to Florence Ave.')


main()
