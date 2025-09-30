class MyCustomMap:
    def __init__(self, N):
        self.size = N
        self.keys = [None] * self.size  # Stores keys
        self.values = [None] * self.size  # Stores corresponding values

    def hash(self, key):
        if isinstance(key, int):
            return key
        elif isinstance(key, float):
            return int((key % 1) * 100000) # Getting the fractional part
        elif isinstance(key, str):
            hash_value = 0
            for char in key:
                hash_value = (hash_value * 31 + ord(char)) % self.size
            return hash_value
        else:
            raise Exception("The given key is not supported!")


    def compress(self, hash_code):
        return hash_code % self.size

    def put(self, key, value):
        hash_code = self.hash(key)
        index = self.compress(hash_code)

        # Linear probing to resolve collision
        original_index = index
        while self.keys[index] is not None:
            if self.keys[index] == key:  # Update value if key exists
                self.values[index] = value
                return
            index = (index + 1) % self.size
            if index == original_index:  # If map is full
                raise Exception("The map is full!")
        
        self.keys[index] = key
        self.values[index] = value

    def get(self, key):
        hash_code = self.hash(key)
        index = self.compress(hash_code)

        # Linear probing to find the key
        original_index = index
        while self.keys[index] is not None:
            if self.keys[index] == key:
                return self.values[index]
            index = (index + 1) % self.size
            if index == original_index:  # If we've looped through all indices
                break
        return None

    def __setitem__(self, key, value):
        self.put(key, value)

    def __getitem__(self, key):
        value = self.get(key)
        if value is None:
            raise KeyError(f"Key {key} not found!")
        return value


# Example usage
map = MyCustomMap(11)
map.put(10, 'a')
map.put(22, 'b')
map.put(31, 'c')
map[9] = 'd'
map[15] = 'e'

print(map.get(31))
print(map[15])
print(map.get(44))
