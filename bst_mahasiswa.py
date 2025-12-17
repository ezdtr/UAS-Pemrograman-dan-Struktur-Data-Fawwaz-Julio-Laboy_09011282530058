import csv

# =========================
# STRUCT / NODE BST
# =========================
class MahasiswaNode:
    def __init__(self, nim, nama, prodi, ipk):
        self.nim = nim
        self.nama = nama
        self.prodi = prodi
        self.ipk = ipk
        self.left = None
        self.right = None


# =========================
# INSERT BST
# =========================
def insert(root, node):
    if root is None:
        return node

    if node.nim < root.nim:
        root.left = insert(root.left, node)
    elif node.nim > root.nim:
        root.right = insert(root.right, node)

    return root


# =========================
# SEARCH BST
# =========================
def search(root, nim):
    if root is None:
        return None
    if root.nim == nim:
        return root
    elif nim < root.nim:
        return search(root.left, nim)
    else:
        return search(root.right, nim)


# =========================
# INORDER TRAVERSAL
# =========================
def inorder(root):
    if root:
        inorder(root.left)
        print(f"NIM: {root.nim} | Nama: {root.nama} | Prodi: {root.prodi} | IPK: {root.ipk}")
        inorder(root.right)


# =========================
# DELETE BST
# =========================
def find_min(node):
    while node.left:
        node = node.left
    return node


def delete(root, nim):
    if root is None:
        return root

    if nim < root.nim:
        root.left = delete(root.left, nim)
    elif nim > root.nim:
        root.right = delete(root.right, nim)
    else:
        # tanpa anak
        if root.left is None and root.right is None:
            return None
        # satu anak
        if root.left is None:
            return root.right
        if root.right is None:
            return root.left
        # dua anak
        successor = find_min(root.right)
        root.nim = successor.nim
        root.nama = successor.nama
        root.prodi = successor.prodi
        root.ipk = successor.ipk
        root.right = delete(root.right, successor.nim)

    return root


# =========================
# UPDATE IPK
# =========================
def update_ipk(root, nim, ipk_baru):
    node = search(root, nim)
    if node:
        node.ipk = ipk_baru
        return True
    return False


# =========================
# LOAD CSV
# =========================
def load_csv(filename):
    root = None
    try:
        with open(filename, newline='') as file:
            reader = csv.DictReader(file)
            for row in reader:
                node = MahasiswaNode(
                    int(row['nim']),
                    row['nama'],
                    row['prodi'],
                    float(row['ipk'])
                )
                root = insert(root, node)
    except FileNotFoundError:
        print("File CSV tidak ditemukan.")
    return root


# =========================
# TAMBAH DATA MANUAL
# =========================
def tambah_mahasiswa(root):
    nim = int(input("NIM: "))
    if search(root, nim):
        print("NIM sudah ada.")
        return root

    nama = input("Nama: ")
    prodi = input("Prodi: ")
    ipk = float(input("IPK: "))

    node = MahasiswaNode(nim, nama, prodi, ipk)
    root = insert(root, node)
    print("Data berhasil ditambahkan.")
    return root


# =========================
# MENU
# =========================
def menu():
    print("\n=== SISTEM DATA MAHASISWA (BST) ===")
    print("1. Tampilkan semua data (terurut)")
    print("2. Cari mahasiswa")
    print("3. Tambah mahasiswa")
    print("4. Update IPK")
    print("5. Hapus mahasiswa")
    print("6. Keluar")


# =========================
# PROGRAM UTAMA
# =========================
def main():
    root = load_csv("mahasiswa.csv")

    while True:
        menu()
        pilihan = input("Pilih menu (1-6): ")

        if pilihan == "1":
            if root:
                inorder(root)
            else:
                print("Data kosong.")

        elif pilihan == "2":
            nim = int(input("Masukkan NIM: "))
            mhs = search(root, nim)
            if mhs:
                print(f"Ditemukan → {mhs.nama}, {mhs.prodi}, IPK {mhs.ipk}")
            else:
                print("Data tidak ditemukan.")

        elif pilihan == "3":
            root = tambah_mahasiswa(root)

        elif pilihan == "4":
            nim = int(input("NIM: "))
            ipk = float(input("IPK baru: "))
            if update_ipk(root, nim, ipk):
                print("IPK berhasil diupdate.")
            else:
                print("Data tidak ditemukan.")

        elif pilihan == "5":
            nim = int(input("NIM yang dihapus: "))
            root = delete(root, nim)
            print("Data berhasil dihapus (jika ada).")

        elif pilihan == "6":
            print("Program selesai.")
            break

        else:
            print("Pilihan tidak valid.")


# =========================
# ENTRY POINT
# =========================
if __name__ == "__main__":
    main()
