# Assignment - Pen, Pencil, and Marker (Polymorphism)


class Pen:
    def write(self):
        print("Pen writes smoothly with ink.")


class Pencil:
    def write(self):
        print("Pencil writes with graphite and can be erased.")


class Marker:
    def write(self):
        print("Marker writes in bold lines on a whiteboard.")


# Put one of each in a list and call write() in a loop
tools = [Pen(), Pencil(), Marker()]

for tool in tools:
    tool.write()
