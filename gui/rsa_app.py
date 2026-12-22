import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
from crypto.rsa_keys import generate_rsa_keys
from crypto.rsa_core import rsa_encrypt_bytes, rsa_decrypt_blocks
from crypto.file_io import save_cipherfile, load_cipherfile, save_privkey, load_privkey
from datetime import datetime


class RSAApp:
    def __init__(self, root):
        self.root = root
        root.title("RSA demo — lab")
        root.geometry("780x560")

        self.pubkey = None
        self.privkey = None

        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=8)

        tk.Button(btn_frame, text="Згенерувати ключі (1024 bits)", command=self.generate_keys)\
            .grid(row=0, column=0, padx=6)

        tk.Button(btn_frame, text="Зберегти приватний ключ", command=self.save_privkey_file)\
            .grid(row=0, column=1, padx=6)

        tk.Button(btn_frame, text="Завантажити приватний ключ", command=self.load_privkey_file)\
            .grid(row=0, column=2, padx=6)

        tk.Button(btn_frame, text="Encrypt & Save", command=self.encrypt_and_save)\
            .grid(row=0, column=3, padx=6)

        tk.Button(btn_frame, text="Load & Decrypt", command=self.load_and_decrypt)\
            .grid(row=0, column=4, padx=6)

        tk.Label(root, text="Message to encrypt:").pack(anchor='w', padx=10)
        self.msg_text = scrolledtext.ScrolledText(root, height=8)
        self.msg_text.pack(fill='x', padx=10, pady=4)

        tk.Label(root, text="Status / Public key (n, e):").pack(anchor='w', padx=10)
        self.status = scrolledtext.ScrolledText(root, height=8)
        self.status.pack(fill='both', padx=10, pady=4)
        self.status.configure(state='disabled')

    def log(self, text: str):
        self.status.configure(state='normal')
        self.status.insert('end', text + '\n')
        self.status.see('end')
        self.status.configure(state='disabled')

    def generate_keys(self):
        self.log("Генерація ключів...")
        keys = generate_rsa_keys(1024)

        self.pubkey = {'n': keys['n'], 'e': keys['e']}
        self.privkey = {'n': keys['n'], 'd': keys['d']}

        self.log(f"Ключі згенеровано. n bits = {keys['n'].bit_length()}")
        self.log(f"e = {keys['e']}")
        self.log("Приватний ключ в памʼяті.")

    def save_privkey_file(self):
        if not self.privkey:
            messagebox.showerror("Помилка", "Немає приватного ключа.")
            return
        filename = filedialog.asksaveasfilename(defaultextension=".txt")
        if filename:
            save_privkey(self.privkey, filename)
            self.log(f"Приватний ключ збережено у {filename}")

    def load_privkey_file(self):
        filename = filedialog.askopenfilename(filetypes=[("Text files", "*.txt")])
        if not filename:
            return
        try:
            pk = load_privkey(filename)
            self.privkey = pk
            self.pubkey = {'n': pk['n'], 'e': 65537}
            self.log(f"Приватний ключ завантажено. bits n = {pk['n'].bit_length()}")
        except Exception as ex:
            messagebox.showerror("Помилка", str(ex))

    def encrypt_and_save(self):
        if not self.pubkey:
            messagebox.showerror("Помилка", "Немає публічного ключа!")
            return

        msg = self.msg_text.get("1.0", "end").encode("utf-8").strip()
        if not msg:
            messagebox.showerror("Помилка", "Порожнє повідомлення.")
            return

        try:
            blocks = rsa_encrypt_bytes(msg, self.pubkey)
            fname = datetime.now().strftime("cipher_%Y%m%d_%H%M%S.bin")
            save_cipherfile(blocks, fname)

            self.log(f"Encrypted → {fname}")
            messagebox.showinfo("OK", f"Encrypted → {fname}")

        except Exception as ex:
            messagebox.showerror("Помилка шифрування", str(ex))

    def load_and_decrypt(self):
        if not self.privkey:
            messagebox.showerror("Помилка", "Немає приватного ключа.")
            return

        filename = filedialog.askopenfilename(
            filetypes=[("Cipher files", "*.bin"), ("All files", "*.*")]
        )
        if not filename:
            return

        try:
            blocks = load_cipherfile(filename)
            plaintext = rsa_decrypt_blocks(blocks, self.privkey)

            try:
                text = plaintext.decode("utf-8")
            except:
                text = plaintext.decode("utf-8", errors="ignore")

            self.log(f"Файл {filename} розшифровано.")

            win = tk.Toplevel(self.root)
            win.title("Decrypted message")

            t = scrolledtext.ScrolledText(win, width=80, height=20)
            t.pack(fill='both', expand=True)
            t.insert('end', text)
            t.configure(state='disabled')

        except Exception as ex:
            messagebox.showerror("Помилка дешифрування", str(ex))
