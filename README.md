
# Vigenère Cipher 

## Overview

This project implements a **menu-driven Vigenère Cipher** using Python.
The Vigenère Cipher is a **polyalphabetic substitution cipher** that uses a repeating keyword to encrypt and decrypt text, making it more secure than simple substitution ciphers like Caesar.

This project demonstrates classical cryptographic concepts used before the development of modern encryption algorithms.

---

## Objectives

* Understand polyalphabetic substitution ciphers
* Learn how keyword-based encryption works
* Implement encryption and decryption logic
* Practice modular and menu-driven Python programming
* Analyze strengths and weaknesses of classical ciphers

---

## Features

* Encrypt plaintext using Vigenère Cipher
* Decrypt ciphertext using Vigenère Cipher
* Keyword-based encryption
* Preserves letter case and non-alphabetic characters
* Menu-driven command-line interface
* Input validation for encryption keys

---

## Technologies Used

* Programming Language: Python 3
* No external libraries required

---

## How Vigenère Cipher Works

1. Choose a keyword
2. Repeat the keyword to match the length of the plaintext
3. Convert letters to numerical values (A=0 to Z=25)
4. Add plaintext and key values modulo 26 for encryption
5. Subtract key values modulo 26 for decryption

---

## How to Run the Program

### Step 1: Verify Python Installation

```
python --version
```

### Step 2: Run the Program

```
python vigenere_cipher.py
```

---

## Menu Options Explained

1. **Encrypt text**
   Encrypts plaintext using a repeating keyword.

2. **Decrypt text**
   Decrypts ciphertext using the same keyword.

3. **Exit**
   Terminates the program safely.

---

## Example

Plaintext:

```
ATTACKATDAWN
```

Key:

```
LEMON
```

Ciphertext:

```
LXFOPVEFRNHR
```

---

## Security Analysis

* Vigenère Cipher is a **symmetric key cipher**
* Stronger than Caesar Cipher due to multiple alphabets
* Vulnerable to Kasiski examination and frequency analysis
* Not secure by modern cryptographic standards

---

## Limitations

* Repeating key creates predictable patterns
* Manual key management required
* No real-world secure communication use

---

## Future Enhancements

* Implement Autokey Vigenère Cipher
* Add brute-force and cryptanalysis tools
* Combine with transposition ciphers
* Create a classical cipher toolkit
* Add file encryption support


