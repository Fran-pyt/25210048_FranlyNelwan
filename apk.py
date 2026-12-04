import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector


def koneksi_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="inventaris_db"
    )


def muat_data(kata_cari=""):
    for item in tabel.get_children():
        tabel.delete(item)
    db = koneksi_db()
    cur = db.cursor()
    if kata_cari:
        cur.execute(
            "SELECT id, item_name, category, stock_quantity, unit_of_measure FROM items WHERE item_name LIKE %s OR category LIKE %s ORDER BY id",
            (f"%{kata_cari}%", f"%{kata_cari}%")
        )
    else:
        cur.execute("SELECT id, item_name, category, stock_quantity, unit_of_measure FROM items ORDER BY id")
    for row in cur.fetchall():
        tabel.insert("", tk.END, values=(row[0], row[1], row[2] or "-", row[3], row[4]))
    cur.close()
    db.close()


def bersihkan_form():
    entry_id.delete(0, tk.END)
    entry_nama.delete(0, tk.END)
    entry_kategori.delete(0, tk.END)
    entry_stok.delete(0, tk.END)
    entry_satuan.delete(0, tk.END)


def tambah_barang():
    nama = entry_nama.get().strip()
    kategori = entry_kategori.get().strip()
    satuan = entry_satuan.get().strip()
    try:
        stok = int(entry_stok.get().strip())
    except ValueError:
        messagebox.showwarning("Peringatan", "Jumlah stok harus berupa angka.")
        return
    if not nama or not satuan:
        messagebox.showwarning("Peringatan", "Nama barang dan satuan wajib diisi.")
        return
    db = koneksi_db()
    cur = db.cursor()
    cur.execute(
        "INSERT INTO items (item_name, category, stock_quantity, unit_of_measure) VALUES (%s, %s, %s, %s)",
        (nama, kategori, stok, satuan)
    )
    db.commit()
    cur.close()
    db.close()
    bersihkan_form()
    muat_data()
    messagebox.showinfo("Sukses", "Barang berhasil ditambahkan.")


def ubah_barang():
    id_teks = entry_id.get().strip()
    if not id_teks:
        messagebox.showwarning("Peringatan", "Pilih data pada tabel terlebih dahulu.")
        return
    nama = entry_nama.get().strip()
    kategori = entry_kategori.get().strip()
    satuan = entry_satuan.get().strip()
    try:
        id_item = int(id_teks)
        stok = int(entry_stok.get().strip())
    except ValueError:
        messagebox.showwarning("Peringatan", "ID dan jumlah stok harus berupa angka.")
        return
    if not nama or not satuan:
        messagebox.showwarning("Peringatan", "Nama barang dan satuan wajib diisi.")
        return
    db = koneksi_db()
    cur = db.cursor()
    cur.execute(
        "UPDATE items SET item_name=%s, category=%s, stock_quantity=%s, unit_of_measure=%s WHERE id=%s",
        (nama, kategori, stok, satuan, id_item)
    )
    db.commit()
    diubah = cur.rowcount
    cur.close()
    db.close()
    if diubah:
        bersihkan_form()
        muat_data()
        messagebox.showinfo("Sukses", "Data barang berhasil diubah.")
    else:
        messagebox.showwarning("Info", "ID barang tidak ditemukan.")


def hapus_barang():
    id_teks = entry_id.get().strip()
    if not id_teks:
        messagebox.showwarning("Peringatan", "Pilih data pada tabel terlebih dahulu.")
        return
    try:
        id_item = int(id_teks)
    except ValueError:
        messagebox.showwarning("Peringatan", "ID harus berupa angka.")
        return
    db = koneksi_db()
    cur = db.cursor()
    cur.execute("DELETE FROM items WHERE id=%s", (id_item,))
    db.commit()
    dihapus = cur.rowcount
    cur.close()
    db.close()
    if dihapus:
        bersihkan_form()
        muat_data()
        messagebox.showinfo("Sukses", "Barang berhasil dihapus.")
    else:
        messagebox.showwarning("Info", "ID barang tidak ditemukan.")


def cari_barang():
    muat_data(entry_cari.get().strip())


def tampil_semua():
    entry_cari.delete(0, tk.END)
    muat_data()


def pilih_baris(event):
    terpilih = tabel.selection()
    if terpilih:
        nilai = tabel.item(terpilih[0], "values")
        bersihkan_form()
        entry_id.insert(0, nilai[0])
        entry_nama.insert(0, nilai[1])
        entry_kategori.insert(0, "" if nilai[2] == "-" else nilai[2])
        entry_stok.insert(0, nilai[3])
        entry_satuan.insert(0, nilai[4])


win = tk.Tk()
win.title("Gudang Barang")
win.geometry("720x460")

frame_atas = tk.Frame(win, padx=10, pady=10)
frame_atas.pack(fill=tk.X)

tk.Label(frame_atas, text="ID").grid(row=0, column=0, sticky="w", padx=4, pady=4)
entry_id = tk.Entry(frame_atas, width=10)
entry_id.grid(row=0, column=1, sticky="w", padx=4, pady=4)

tk.Label(frame_atas, text="Nama Barang").grid(row=0, column=2, sticky="w", padx=4, pady=4)
entry_nama = tk.Entry(frame_atas, width=22)
entry_nama.grid(row=0, column=3, sticky="w", padx=4, pady=4)

tk.Label(frame_atas, text="Kategori").grid(row=1, column=0, sticky="w", padx=4, pady=4)
entry_kategori = tk.Entry(frame_atas, width=18)
entry_kategori.grid(row=1, column=1, columnspan=2, sticky="w", padx=4, pady=4)

tk.Label(frame_atas, text="Jumlah Stok").grid(row=1, column=2, sticky="w", padx=4, pady=4)
entry_stok = tk.Entry(frame_atas, width=10)
entry_stok.grid(row=1, column=3, sticky="w", padx=4, pady=4)

tk.Label(frame_atas, text="Satuan").grid(row=2, column=0, sticky="w", padx=4, pady=4)
entry_satuan = tk.Entry(frame_atas, width=18)
entry_satuan.grid(row=2, column=1, columnspan=2, sticky="w", padx=4, pady=4)

frame_tombol = tk.Frame(win, padx=10, pady=5)
frame_tombol.pack(fill=tk.X)

tk.Button(frame_tombol, text="Tambah", width=10, command=tambah_barang).pack(side=tk.LEFT, padx=4)
tk.Button(frame_tombol, text="Ubah", width=10, command=ubah_barang).pack(side=tk.LEFT, padx=4)
tk.Button(frame_tombol, text="Hapus", width=10, command=hapus_barang).pack(side=tk.LEFT, padx=4)
tk.Button(frame_tombol, text="Bersihkan", width=10, command=bersihkan_form).pack(side=tk.LEFT, padx=4)

frame_cari = tk.Frame(win, padx=10, pady=5)
frame_cari.pack(fill=tk.X)

tk.Label(frame_cari, text="Cari").pack(side=tk.LEFT, padx=4)
entry_cari = tk.Entry(frame_cari, width=25)
entry_cari.pack(side=tk.LEFT, padx=4)
tk.Button(frame_cari, text="Cari", width=8, command=cari_barang).pack(side=tk.LEFT, padx=4)
tk.Button(frame_cari, text="Tampil Semua", width=12, command=tampil_semua).pack(side=tk.LEFT, padx=4)

kolom = ("id", "nama", "kategori", "stok", "satuan")
tabel = ttk.Treeview(win, columns=kolom, show="headings", height=12)
tabel.heading("id", text="ID")
tabel.heading("nama", text="Nama Barang")
tabel.heading("kategori", text="Kategori")
tabel.heading("stok", text="Stok")
tabel.heading("satuan", text="Satuan")
tabel.column("id", width=50, anchor="center")
tabel.column("nama", width=220)
tabel.column("kategori", width=150)
tabel.column("stok", width=80, anchor="center")
tabel.column("satuan", width=100, anchor="center")
tabel.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
tabel.bind("<<TreeviewSelect>>", pilih_baris)

muat_data()
win.mainloop()