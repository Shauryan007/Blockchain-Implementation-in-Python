# Blockchain Implementation in Python

## Objective
The objective of this project is to implement a basic blockchain from scratch to understan:
- Cryptographic hashing
- Block chaining
- Data integrity
- Proof-of-Work
  
---

## Block Structure

Each block in the blockchain contains the following components:

- **Index**  
  Indicates the position of the block in the blockchain.
  
- **Nonce**  
  A number that is incremented during mining to satisfy the Proof-of-Work condition.
  
- **Timestamp**  
  Records the exact time when the block is created.

- **Data**  
  Stores the information contained in the block (e.g., "Web3 is the future.").

- **Previous Hash**  
  Stores the hash of the previous block, linking blocks together and forming the chain.

- **Hash**  
  A SHA-256 hash calculated using the block’s index, nonce, timestamp, data and previous hash.

The hash uniquely represents the block.  
Any change in block data produces a completely different hash, making tampering evident.

---

## Blockchain Validation Logic (Tamper Detection)

The blockchain validates integrity using the `is_valid()` function, which performs the following checks:  

1. **Hash Integrity Check**  
   The block’s hash is recalculated using its stored contents.  
   If the recalculated hash does not match the stored hash, the block has been tampered with.

3. **Chain Linking Check**  
   The `previous_hash` of the current block is compared with the actual hash of the previous block.  
   If they do not match, the blockchain structure is broken.

If either check fails, the blockchain is declared invalid.   
This makes the blockchain tamper-evident, since modifying any block affects all subsequent blocks.

---

## Proof-of-Work Approach

This implementation includes a basic Proof-of-Work (PoW) mechanism.

- Each block starts with a nonce value of 0.
- The block hash is repeatedly recalculated while incrementing the nonce.
- Mining continues until the hash satisfies the difficulty rule.
- The difficulty is defined as the number of leading zeros required in the hash.

### Example: 
Difficulty = 2 → Hash must start with `"00"`

This process makes block creation computationally expensive and helps prevent tampering.

---
