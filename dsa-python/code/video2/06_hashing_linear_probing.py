# Source: CampusX DSA using Python (Video 2, hashing_linear_probing.ipynb)
# Exact repo class implementation with runnable test cases.


class Dictionary:

  def __init__(self, size):
    self.size = size
    self.slots = [None] * self.size
    self.data = [None] * self.size

  def put(self, key, value):
    hash_value = self.hash_function(key)

    if self.slots[hash_value] == None:
      self.slots[hash_value] = key
      self.data[hash_value] = value

    else:

      if self.slots[hash_value] == key:
        self.data[hash_value] = value
      else:
        new_hash_value = self.rehash(hash_value)

        while self.slots[new_hash_value] != None and self.slots[new_hash_value] != key:
          new_hash_value = self.rehash(new_hash_value)

        if self.slots[new_hash_value] == None:
          self.slots[new_hash_value] = key
          self.data[new_hash_value] = value
        else:
          self.data[new_hash_value] = value

  def get(self, key):
    start_position = self.hash_function(key)
    current_position = start_position

    while self.slots[current_position] != None:

      if self.slots[current_position] == key:
        return self.data[current_position]

      current_position = self.rehash(current_position)

      if current_position == start_position:
        return "Not Found"

    return "None wala Not Found"

  def __str__(self):

    for i in range(len(self.slots)):
      if self.slots[i] != None:
        print(self.slots[i], ":", self.data[i], end=' ')

    return ""

  def __getitem__(self, key):
    return self.get(key)

  def __setitem__(self, key, value):
    self.put(key, value)

  def rehash(self, old_hash):
    return (old_hash + 1) % self.size

  def hash_function(self, key):

    return abs(hash(key)) % self.size


if __name__ == "__main__":
  print("=== Test 1: Repo notebook basic cells ===")
  D1 = Dictionary(3)
  print("Initial slots:", D1.slots)
  print("Initial data:", D1.data)

  D1['python'] = 56
  D1['c'] = 1000
  print("Lookup missing 'dtjtr':", repr(D1["dtjtr"]))
  print("Lookup 'python':", D1["python"])
  print("Print D1:")
  print(D1)

  print("\n=== Test 2: Update existing key & fill remaining slot ===")
  D1['python'] = 5000
  D1['java'] = 200
  print("Slots after full:", D1.slots)
  print("Data after full:", D1.data)
  print("Lookup 'java':", D1['java'])
  print("Lookup missing 'ruby' when table is full:", repr(D1['ruby']))

  print("\n=== Test 3: Mutable key raises TypeError ===")
  try:
    D1[[1, 2, 3]] = "Hello"
  except TypeError as e:
    print("Caught TypeError:", e)

  print("\n=== Test 4: Deterministic integer collision trace (size=5) ===")
  D_int = Dictionary(5)
  for k, v in [(36, "a"), (41, "b"), (22, "c"), (37, "d"), (51, "e")]:
    D_int[k] = v
  print("Slots (36, 41, 22, 37, 51):", D_int.slots)
  print("Data:", D_int.data)
  # Note: Calling D_int[99] = "overflow" on a full table triggers an infinite loop
  # in the original repo put() because it lacks a full-table cycle check.
