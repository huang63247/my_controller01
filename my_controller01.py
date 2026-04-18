"""my_controller01 controller."""

from robodyno.components import Motor
from robodyno.interfaces import Webots
webots = Webots()
motor = Motor(webots, 0x11)

motor.position_track_mode(5, 2, 2)
motor.enable()
motor.set_pos(-31.4)

while True:
    print(f'pos: {motor.get_pos():.2f}, vel: {motor.get_vel():.2f}')
    if webots.sleep(0.5) == -1:
        break
