from pybricks.hubs import EV3Brick;
from pybricks.ev3devices import TouchSensor, Motor, ColorSensor, UltrasonicSensor;
from pybricks.parameters import Port;
from pybricks.robotics import DriveBase;

ev3 = EV3Brick();
touch_sensor = TouchSensor(Port.1);
