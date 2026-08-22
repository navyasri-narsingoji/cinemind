from collections.abc import MutableMapping


TOMBSTONE = object()


class HashMap(MutableMapping):
    def __init__(self, capacity=8):
        self.capacity = capacity
        self.table = [None] * capacity
        self.size = 0

    def _hash(self, key):
        return hash(key) % self.capacity

    def _find_slot(self, key):
        index = self._hash(key)
        start_index = index
        first_tombstone = None

        while True:
            item = self.table[index]

            if item is None:
                if first_tombstone is not None:
                    return first_tombstone
                return index

            if item is TOMBSTONE:
                if first_tombstone is None:
                    first_tombstone = index

            elif item[0] == key:
                return index

            index = (index + 1) % self.capacity

            if index == start_index:
                if first_tombstone is not None:
                    return first_tombstone
                raise RuntimeError("HashMap is full")

    def _resize(self):
        new_capacity = self.capacity * 2
        old_table = self.table

        self.capacity = new_capacity
        self.table = [None] * self.capacity
        self.size = 0

        for item in old_table:
            if item is not None and item is not TOMBSTONE:
                self[item[0]] = item[1]

    def __setitem__(self, key, value):
        if (self.size + 1) / self.capacity > 0.7:
            self._resize()

        index = self._find_slot(key)

        if self.table[index] is None or self.table[index] is TOMBSTONE:
            self.size += 1

        self.table[index] = (key, value)

    def __getitem__(self, key):
        index = self._hash(key)
        start_index = index

        while True:
            item = self.table[index]

            if item is None:
                raise KeyError(key)

            if item is TOMBSTONE:
                index = (index + 1) % self.capacity

            elif item[0] == key:
                return item[1]

            else:
                index = (index + 1) % self.capacity

            if index == start_index:
                raise KeyError(key)

    def __len__(self):
        return self.size

    def __iter__(self):
        for item in self.table:
            if item is not None and item is not TOMBSTONE:
                yield item[0]

    def __delitem__(self, key):
        index = self._hash(key)
        start_index = index

        while True:
            item = self.table[index]

            if item is None:
                raise KeyError(key)

            if item is TOMBSTONE:
                index = (index + 1) % self.capacity

            elif item[0] == key:
                self.table[index] = TOMBSTONE
                self.size -= 1
                return

            else:
                index = (index + 1) % self.capacity

            if index == start_index:
                raise KeyError(key)
