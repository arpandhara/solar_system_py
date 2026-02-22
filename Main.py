try:
    import sys
    import math
    from vpython import *
    from planet import Planet
    from satellite import Satellite
    from star import Star
except ImportError as error:
    print("Error during loading module. {}".format(error))
    sys.exit(2)


# WIDGETS:
def start_flag_button(b):
    """Function to start/stop animation (axis and orbit rotations)"""
    global start_flag
    start_flag = not start_flag
    if start_flag:
        b.text = "Pause"
    else:
        b.text = "<b>START</b>"


def time_scale_menu(m):
    """Function to set time_scale to selected from list menu"""
    global time_scale
    if m.selected == '1s = 1h':
        time_scale = 3600
    elif m.selected == '1s = 24h':
        time_scale = 3600 * 24
    elif m.selected == '1s = 30days':
        time_scale = 3600 * 24 * 30
    elif m.selected == '1s = 90days':
        time_scale = 3600 * 24 * 30 * 3


def camera_menu(m):
    """This function position camera.center to selected object from list menu"""
    if m.selected in solar_system:
        scene.camera.follow(solar_system[m.selected].obj)


def trail_flag_button(b):
    """Function to set trail_flag value (T/F) taken from user"""
    global trail_flag
    trail_flag = not trail_flag
    if trail_flag:
        b.text = "trail is on"
    else:
        b.text = "trail is off"

def _apply_camera():
    """Rebuild camera.pos and camera.axis from spherical coords"""
    x = cam_r * math.sin(cam_theta) * math.cos(cam_phi)
    y = cam_r * math.cos(cam_theta)
    z = cam_r * math.sin(cam_theta) * math.sin(cam_phi)
    scene.camera.pos = vector(x, y, z)
    scene.camera.axis = vector(-x, -y, -z)   # always look at origin


def on_keydown(evt):
    """Handle keyboard camera controls"""
    global cam_r, cam_theta, cam_phi
    step_angle = math.radians(3)   # 3° per key press
    zoom_step  = 0.05              # 5% zoom per key press

    key = evt.key
    if key == 'left':
        cam_phi   -= step_angle
    elif key == 'right':
        cam_phi   += step_angle
    elif key == 'up':
        cam_theta  = max(math.radians(5),  cam_theta - step_angle)   # clamp: don't go past top
    elif key == 'down':
        cam_theta  = min(math.radians(175), cam_theta + step_angle)  # clamp: don't go past bottom
    elif key in ('z', 'Z'):
        cam_r     *= (1 - zoom_step)   # zoom in
    elif key in ('x', 'X'):
        cam_r     *= (1 + zoom_step)   # zoom out
    elif key in ('r', 'R'):
        cam_r, cam_theta, cam_phi = CAM_R0, CAM_THETA0, CAM_PHI0  # reset
    else:
        return
    _apply_camera()


if __name__ == '__main__':
    PLANET_SCALE = 0.0001  # 0.0001
    DISTANCE_SCALE = 0.0000002  # 0.0000002
    SUN_SCALE = 0.1 * PLANET_SCALE  # 0.1
    REFRESH_RATE = 120  # [how much per second]
    time_scale = 1 * 3600  # [sec]
    start_flag = False
    trail_flag = False

    # SCENE:
    scene = canvas(width=1500, height=700)
    scene.title = int(0.1 * scene.width) * ' ' + 'Solar System 3D\n',
    scene.ambient = color.gray(0.7)
    scene.autoscale = False
    scene.lights = []

    # ── Camera initial spherical coords (isometric-style view) ──
    CAM_R0     = 0.045          # distance from sun
    CAM_THETA0 = math.radians(65)  # 65° from top  → nice elevated view
    CAM_PHI0   = math.radians(30)  # 30° azimuth
    cam_r, cam_theta, cam_phi = CAM_R0, CAM_THETA0, CAM_PHI0
    scene.up = vector(0, 1, 0)
    _apply_camera()

    # Bind keyboard events for 3D camera movement
    scene.bind('keydown', on_keydown)

    scene.caption = (
        "<b>Camera controls</b>\n"
        "  ← → arrows : orbit left / right\n"
        "  ↑ ↓ arrows : tilt up / down\n"
        "  Z / X      : zoom in / out\n"
        "  R          : reset camera\n"
        "  Right-drag : free rotate  |  Scroll : zoom\n"
    )

    sun = Star(1392000, 27 * 24, 'textures/sunmap.jpg', 0, time_scale, REFRESH_RATE, SUN_SCALE)
    mercury = Planet(4879, 57910000, 58.65 * 24, 87.969, 'textures/mercurymap.jpg', 0, sun, PLANET_SCALE,
                     DISTANCE_SCALE, time_scale, REFRESH_RATE, inclination_deg=7.0)
    venus = Planet(12100, 108200000, 243 * 24, 224.7, 'textures/venusmap.jpg', 0, sun, PLANET_SCALE, DISTANCE_SCALE,
                   time_scale, REFRESH_RATE, inclination_deg=3.39)
    earth = Planet(12740, 149600000, 23.93, 365.25, 'textures/earthmap1k.jpg', 0, sun, PLANET_SCALE, DISTANCE_SCALE,
                   time_scale, REFRESH_RATE, inclination_deg=0.0)
    moon = Satellite(3476, 380000, 27.3 * 24, 27.3, 'textures/moonmap4k.jpg', 0, earth)
    mars = Planet(6779, 227900000, 24.62, 686.738, 'textures/mars_1k_color.jpg', 0, sun, PLANET_SCALE, DISTANCE_SCALE,
                  time_scale, REFRESH_RATE, inclination_deg=1.85)
    jupiter = Planet(139800, 778600000, 9.8, 11 * 365.25 + 315, 'textures/jupitermap.jpg', 0, sun, PLANET_SCALE,
                     DISTANCE_SCALE, time_scale, REFRESH_RATE, inclination_deg=1.31)
    saturn = Planet(116500, 1433000000, 10.23, 29 * 365.25 + 167, 'textures/saturnmap.jpg', 0, sun, PLANET_SCALE,
                    DISTANCE_SCALE, time_scale, REFRESH_RATE, inclination_deg=2.49)
    uranus = Planet(50720, 2877000000, 10.82, 84.014 * 365.25, 'textures/uranusmap.jpg', 0, sun, PLANET_SCALE,
                    DISTANCE_SCALE, time_scale, REFRESH_RATE, inclination_deg=0.77)
    neptune = Planet(49250, 4503000000, 15.67, 167.78 * 365.25, 'textures/neptunemap.jpg', 0, sun, PLANET_SCALE,
                     DISTANCE_SCALE, time_scale, REFRESH_RATE, inclination_deg=1.77)

    solar_system = {'sun': sun, 'mercury': mercury, 'venus': venus, 'earth': earth, 'moon': moon, 'mars': mars,
                    'jupiter': jupiter, 'saturn': saturn, 'uranus': uranus, 'neptune': neptune}

    button(text='<b>START</b>', pos=scene.title_anchor, bind=start_flag_button)
    scene.caption = ''
    menu(choices=['1s = 1h', '1s = 24h', '1s = 30days', '1s = 90days'], bind=time_scale_menu, pos=scene.title_anchor)
    menu(choices=list(solar_system.keys()), bind=camera_menu, pos=scene.title_anchor)
    button(text='trail', pos=scene.title_anchor, bind=trail_flag_button)

    for obj in list(solar_system.values()):
        if type(obj) == Star:
            obj.light_on()

    # MAIN LOOP:
    while True:
        rate(REFRESH_RATE)
        for obj in list(solar_system.values()):
            obj.update(time_scale)
            if start_flag:
                obj.rotate_axis()
                if type(obj) == Planet:
                    if trail_flag:
                        obj.trail(0)
                    else:
                        obj.clear_trail()
                if type(obj) != Star:
                    obj.rotate_orbit()