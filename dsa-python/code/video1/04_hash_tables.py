"""
Reconstructed from narration (verify) - Jovian notebook returned HTTP 502.
Video 1 (freeCodeCamp / Jovian DSA in Python by Aakash N S, video ID: pkYVOmU3MgA)
Section: Assignment 2 - Hash Tables & Python Dictionaries (Basic + Linear Probing)
Timestamps: 04:30:33 - 05:16:47 (t=16233 - t=19007)
"""

MAX_HASH_TABLE_SIZE = 4096


def get_index(data_list, a_string):
    """Compute a list index by summing ord() of each character modulo len(data_list)."""
    result = 0
    for a_character in a_string:
        a_number = ord(a_character)
        result += a_number
    list_index = result % len(data_list)
    return list_index


class BasicHashTable:
    """Simple hash table without collision handling (collisions overwrite)."""

    def __init__(self, max_size=MAX_HASH_TABLE_SIZE):
        self.data_list = [None] * max_size

    def insert(self, key, value):
        idx = get_index(self.data_list, key)
        self.data_list[idx] = (key, value)

    def find(self, key):
        idx = get_index(self.data_list, key)
        kv = self.data_list[idx]
        if kv is None:
            return None
        _, value = kv
        return value

    def update(self, key, value):
        idx = get_index(self.data_list, key)
        self.data_list[idx] = (key, value)

    def list_all(self):
        return [kv[0] for kv in self.data_list if kv is not None]


def get_valid_index(data_list, key):
    """Find an empty slot or matching-key slot using linear probing with wrap-around."""
    idx = get_index(data_list, key)
    while True:
        kv = data_list[idx]
        if kv is None:
            return idx
        k, _ = kv
        if k == key:
            return idx
        idx += 1
        if idx == len(data_list):
            idx = 0


class ProbingHashTable:
    """Hash table resolving collisions via linear probing."""

    def __init__(self, max_size=MAX_HASH_TABLE_SIZE):
        self.data_list = [None] * max_size

    def insert(self, key, value):
        idx = get_valid_index(self.data_list, key)
        self.data_list[idx] = (key, value)

    def find(self, key):
        idx = get_valid_index(self.data_list, key)
        kv = self.data_list[idx]
        return None if kv is None else kv[1]

    def update(self, key, value):
        idx = get_valid_index(self.data_list, key)
        self.data_list[idx] = (key, value)

    def list_all(self):
        return [kv[0] for kv in self.data_list if kv is not None]


if __name__ == "__main__":
    # Verify get_index behavior
    data_list = [None] * MAX_HASH_TABLE_SIZE
    assert len(data_list) == 4096
    assert get_index(data_list, "") == 0
    assert get_index(data_list, "Aakash") == 585

    data_list2 = [None] * 48
    assert get_index(data_list2, "Aakash") == 9

    # Verify BasicHashTable
    basic_table = BasicHashTable(max_size=1024)
    assert len(basic_table.data_list) == 1024
    basic_table.insert("Aakash", "9999999999")
    basic_table.insert("Hemanth", "8888888888")
    assert basic_table.find("Hemanth") == "8888888888"
    basic_table.update("Aakash", "7777777777")
    assert basic_table.find("Aakash") == "7777777777"
    assert basic_table.list_all() == ["Aakash", "Hemanth"]

    # Demonstrate collision in BasicHashTable ('listen' and 'silent' both hash to 655)
    assert get_index(data_list, "listen") == 655
    assert get_index(data_list, "silent") == 655
    basic_table.insert("listen", 99)
    basic_table.insert("silent", 200)
    assert basic_table.find("listen") == 200  # Overwritten!

    # Verify ProbingHashTable resolves collision
    probing_table = ProbingHashTable()
    probing_table.insert("listen", 99)
    probing_table.insert("silent", 200)
    assert probing_table.find("listen") == 99
    assert probing_table.find("silent") == 200
    assert probing_table.find("unknown") is None

    probing_table.update("listen", 101)
    assert probing_table.find("listen") == 101
    assert set(probing_table.list_all()) == {"listen", "silent"}

    # Verify wrap-around in get_valid_index
    tiny = [None] * 4
    idx_a = get_valid_index(tiny, "d")  # ord('d') = 100 -> 100 % 4 = 0
    tiny[0] = ("d", 1)
    tiny[1] = ("h", 2)  # 104 % 4 = 0 -> probes to 1
    assert get_valid_index(tiny, "l") == 2  # 108 % 4 = 0 -> probes past 0, 1 to 2

    tiny_wrap = [("a", 1), None, None, ("c", 3)]  # ord('c')=99 -> 99%4=3
    assert get_valid_index(tiny_wrap, "g") == 1  # ord('g')=103 -> 3(taken)->0(taken)->1

    print("04_hash_tables.py: ALL CHECKS PASSED")
