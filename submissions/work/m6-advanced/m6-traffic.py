from enum import Enum


class Light(Enum):
    RED = "red"
    GREEN = "green"
    AMBER = "amber"

    def next(self):
        order = [Light.RED, Light.GREEN, Light.AMBER]
        current_index = order.index(self)
        return order[(current_index + 1) % len(order)]

    @property
    def seconds(self):
        durations = {
            Light.RED: 30,
            Light.GREEN: 25,
            Light.AMBER: 5
        }
        return durations[self]


light = Light.RED

for _ in range(4):
    print(light.name, light.seconds)
    light = light.next()