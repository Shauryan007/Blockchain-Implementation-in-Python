import hashlib
import time

class Block:
    def __init__(self, index, data, previous_hash, difficulty=3):
        self.index = index
        self.timestamp = time.time()
        self.data = data
        self.previous_hash = previous_hash
        self.nonce = 0
        self.hash = self.mine_block(difficulty)

    def calculate_hash(self):
        block_string = (
            str(self.index)
            + str(self.nonce)
            + str(self.timestamp)
            + str(self.data)
            + str(self.previous_hash)
        )
        return hashlib.sha256(block_string.encode()).hexdigest()

    def mine_block(self, difficulty):
        target = "0" * difficulty
        while True:
            hash_value = self.calculate_hash()
            if hash_value.startswith(target):
                return hash_value
            self.nonce += 1

class Blockchain:
    def __init__(self, difficulty=3):
        self.difficulty = difficulty
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        return Block(0, "Genesis Block", "0", self.difficulty)

    def get_latest_block(self):
        return self.chain[-1]

    def add_block(self, data):
        latest_block = self.get_latest_block()
        new_block = Block(
            index=len(self.chain),
            data=data,
            previous_hash=latest_block.hash,
            difficulty=self.difficulty,
        )
        self.chain.append(new_block)

    def is_valid(self):
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i - 1]
            if current.hash != current.calculate_hash():
                return False
            if current.previous_hash != previous.hash:
                return False
        return True

BC = Blockchain(difficulty=3)

BC.add_block("Simple blockchain.")
BC.add_block("Web3 is the future.")
BC.add_block("Satoshi Nakamoto is the GOAT.")

for block in BC.chain:
    print("Index:", block.index)
    print("Nonce:", block.nonce)
    print("Timestamp:", block.timestamp)
    print("Data:", block.data)
    print("Previous Hash:", block.previous_hash)
    print("Hash:", block.hash)
    print("\n")

print("Blockchain valid?", BC.is_valid())