"""This module include Planet class"""
from vpython import sphere, vector, pi, sin, cos, cross, norm
import math


class Planet:
    def __init__(self, diameter, distance_to_sun, rotation_period_in_hours, orbital_period_in_days, texture, mass,
                 star, planet_scale, distance_scale, time_scale, refresh_rate, inclination_deg=0.0):
        try:
            self.radius = diameter / 2
            self.distance_to_sun = distance_to_sun
            self.rotation_speed = 2 * pi / (rotation_period_in_hours * 3600)  # [rad/sec]
            self.orbit_speed = 2 * pi / (orbital_period_in_days * 3600 * 24)
            self.texture = texture
            self.mass = mass
            self.star = star
            self.planet_scale = planet_scale
            self.distance_scale = distance_scale
            self.time_scale = time_scale
            self.refresh_rate = refresh_rate

            # Orbital inclination in radians (tilt of orbit relative to ecliptic plane)
            self.inclination = math.radians(inclination_deg)

            # Orbit normal axis (tilted from Y axis by inclination around Z axis)
            self.orbit_axis = vector(
                sin(self.inclination),
                cos(self.inclination),
                0
            )

            # Starting position: offset along X, then tilt perpendicular to orbit_axis in XZ plane
            dist = self.distance_to_sun * self.distance_scale
            self.obj = sphere(
                radius=self.radius * self.planet_scale,
                pos=vector(-dist * cos(self.inclination), dist * sin(self.inclination), 0),
                texture=self.texture,
                make_trail=False
            )
            self.sum_ang = 0
        except TypeError:
            print("TypeError: wrong arguments type!!")
        except ZeroDivisionError:
            print("ERROR: Rotation period and orbital period can't be zero")

    def update(self, time_scale):
        """This method is used to update time_scale which can be changed from outside this class"""
        self.time_scale = time_scale
        self.obj.interval = 1 / (self.orbit_speed * self.time_scale)

    def rotate_axis(self):
        """Method that rotates planet on its own axis (tilted by inclination)"""
        try:
            self.obj.rotate(angle=self.rotation_speed * self.time_scale / self.refresh_rate,
                            axis=self.orbit_axis)
        except ZeroDivisionError:
            print("ERROR: REFRESH_RATE is 0")
        except (AttributeError, TypeError):
            print("ERROR: wrong arguments type while initializing!!")

    def rotate_orbit(self):
        """Method that rotates planet around a star on inclined orbit plane"""
        try:
            ang = self.orbit_speed * self.time_scale / self.refresh_rate
            self.obj.rotate(angle=ang, axis=self.orbit_axis, origin=self.star.obj.pos)
            self.sum_ang += ang
        except ZeroDivisionError:
            print("ERROR: REFRESH_RATE is 0")
        except (AttributeError, TypeError):
            print("ERROR: wrong arguments type while initializing!!")

    def trail(self, trail_radius=0):
        """This method draws trail behind a planet (if you don't give any value to trail_radius, trail will resize
        when zooming in or out)"""
        try:
            if self.sum_ang > 2 * pi:
                self.obj.make_trail = False
            else:
                if trail_radius == 0:
                    self.obj.trail_radius = trail_radius
                self.obj.make_trail = True
        except AttributeError:
            print("ERROR: wrong arguments type while initializing!!")

    def clear_trail(self):
        """This method should be used when you want to no longer draw a trail and delete it"""
        self.obj.make_trail = False
        self.obj.clear_trail()
        self.sum_ang = 0
