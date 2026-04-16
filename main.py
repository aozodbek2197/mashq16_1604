# 1-mashq
import time

class Scheduler:
    def run(self, func, delay):
        time.sleep(delay)
        func()
# 2-mashq
class StateMachine:
    def __init__(self):
        self.state = "idle"

    def change(self, state):
        self.state = state
# 3-mashq
class Validator:
    def validate(self, data):
        if not data:
            raise ValueError("Xato")
# 4-mashq
import json

class Serializer:
    def serialize(self, obj):
        return json.dumps(obj)

    def deserialize(self, data):
        return json.loads(data)
# 5-mashq
class App:
    def __init__(self):
        self.router = {}

    def route(self, path):
        def wrapper(func):
            self.router[path] = func
            return func
        return wrapper

    def run(self, path):
        if path in self.router:
            return self.router[path]()
