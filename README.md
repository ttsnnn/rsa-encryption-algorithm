

# RSA Encryption Algorithm

A Python laboratory project implementing the RSA asymmetric encryption algorithm with a graphical user interface built using Tkinter.

The application supports RSA key generation, message encryption and decryption, and saving encrypted data and private keys to files.

## Technologies

- Python 3
- Tkinter
- Python Standard Library (`secrets`, `math`, `datetime`)

## Features

- RSA key pair generation using large probable prime numbers.
- Miller–Rabin primality test.
- Public and private key generation.
- Modular inverse calculation using the Extended Euclidean Algorithm.
- Message encryption using a public key.
- Message decryption using a private key.
- Block-based message processing.
- Saving encrypted data to timestamped `.bin` files.
- Loading encrypted files for decryption.
- Saving and loading private keys.
- Displaying decrypted messages in a separate GUI window.
- Operation logging in the application interface.

## Project Structure

```text
rsa-encryption-algorithm/
├── crypto/
│   ├── __init__.py
│   ├── file_io.py
│   ├── primality.py
│   ├── rsa_core.py
│   └── rsa_keys.py
├── gui/
│   ├── __init__.py
│   └── rsa_app.py
├── main.py
└── README.md
```

## Main Modules

### `crypto/primality.py`

Implements the Miller–Rabin probabilistic primality test used to check candidate prime numbers during RSA key generation.

### `crypto/rsa_keys.py`

Responsible for generating RSA keys and performing mathematical operations:

- Generating large probable prime numbers.
- Calculating the RSA modulus `n`.
- Calculating Euler's totient function `φ(n)`.
- Selecting the public exponent `e = 65537`.
- Calculating the private exponent `d` using the modular inverse.

### `crypto/rsa_core.py`

Contains the core RSA encryption and decryption operations:

- Converting byte sequences to integers and back.
- Splitting messages into blocks.
- Encrypting blocks using modular exponentiation.
- Decrypting blocks using the private key.

### `crypto/file_io.py`

Provides functions for saving and loading encrypted blocks and private keys.

### `gui/rsa_app.py`

Implements the Tkinter graphical interface, including key generation, encryption, decryption, file operations, and status logging.

### `main.py`

Application entry point.

## Running the Project

1. Make sure Python 3 is installed.
2. Clone the repository:

   ```bash
   git clone https://github.com/ttsnnn/rsa-encryption-algorithm.git
   ```

3. Navigate to the project directory:

   ```bash
   cd rsa-encryption-algorithm
   ```

4. Run the application:

   ```bash
   python main.py
   ```

5. Use the graphical interface to:
   - Generate an RSA key pair.
   - Save or load a private key.
   - Enter a message and encrypt it.
   - Load an encrypted file and decrypt its contents.

## Academic Context

Developed as part of a university laboratory assignment to practice implementing asymmetric cryptography, RSA key generation, modular arithmetic, primality testing, and GUI development with Tkinter.

**Note:** This implementation is intended for educational purposes. It uses textbook RSA without secure padding, such as OAEP, and should not be used to protect sensitive information.

