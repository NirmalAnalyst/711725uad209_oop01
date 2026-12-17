class UniqueList(list):
    def append(self, item):
        if item not in self:
            super().append(item)

    def extend(self, items):
        for item in items:
            self.append(item)


tags = UniqueList()
tags.append("python")
tags.append("oop")
tags.append("python")
tags.extend(["oop", "classes"])

print(tags)
print(len(tags))
