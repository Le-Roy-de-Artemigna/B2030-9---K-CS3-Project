active_objects = []

class Entity:
    def __init__(self, *components, x = 0, y = 0):
        self.components = []

        for component in components:
            self.add(component)
            
        self.x = x
        self.y = y

    def add(self, component):
        self.components.append(component)
        component.entity = self

        if hasattr(component, "update"):
            active_objects.append(component)

    def remove(self, kind):
        component = self.get(kind)

        if component is not None:
            component.entity = None
            self.components.remove(component)

            if component in active_objects:
                active_objects.remove(component)

    def has(self, kind): #We use "kind" instead of "type" as "type" is a built-in Python function.
        for component in self.components:
            if isinstance(component, kind):
                return True
            
        return False

    def get(self, kind): #We use "kind" instead of "type" as "type" is a built-in Python function.
        for component in self.components:
            if isinstance(component, kind):
                return component
            
        return None
    