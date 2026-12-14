# MULTI-MODAL TRANSPORTATION BOOKING SYSTEM
#   1. LinkedList : dictionary node + pointer "next"
#   2. Stack      : numpy array + pointer top (push/pop)
#   3. Queue      : numpy array + pointer front & rear (enqueue/dequeue)
#   4. Set        : set() bawaan Python (.add, .remove, in)
#   5. Map        : dict bawaan Python (key-value, del)
#   6. BST        : dictionary node (kiri, kanan) + inorder traversal
#   7. Graph      : adjacency list + Dijkstra (heapq) & BFS (deque)

import os
import random
import heapq
from collections import deque
import numpy as np

KOLOM = "ABCD"
TOTAL_KURSI = 20
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


# ================= CLASS STACK =================
class Stack:
    def __init__(self, maks=50):
        self.maks = maks
        self.data = np.empty(maks, dtype=object)
        self.top = 0
        self.bottom = 0

    def isEmpty(self):
        return self.top == self.bottom

    def push(self, data):
        if self.top == self.maks:
            print("Stack Overflow (Riwayat penuh)")
        else:
            self.data[self.top] = data
            self.top += 1

    def pop(self):
        if self.isEmpty():
            print("Stack Underflow (Riwayat kosong)")
            return None
        self.top -= 1
        data = self.data[self.top]
        self.data[self.top] = None
        return data

    def display(self):
        print("Riwayat (paling atas = terbaru):")
        for i in range(self.top - 1, -1, -1):
            a = self.data[i]
            print(" ", a[0], a[1], "|", a[2], "|", a[3], "| kursi", a[4])


# ================= CLASS QUEUE =================
class Queue:
    def __init__(self, size=50):
        self.size = size
        self.data = np.empty(size, dtype=object)
        self.front = 0
        self.rear = 0

    def isFull(self):
        return self.rear == self.size

    def isEmpty(self):
        return self.front == self.rear

    def jumlah(self):
        return self.rear - self.front

    def enqueue(self, data):
        if self.isFull():
            print("Queue Overflow (Waiting list penuh)")
        else:
            self.data[self.rear] = data
            self.rear += 1

    def dequeue(self):
        if self.isEmpty():
            print("Queue Underflow (Waiting list kosong)")
            return None
        data = self.data[self.front]
        self.data[self.front] = None
        self.front += 1
        return data

    def display(self):
        if self.isEmpty():
            print("Waiting list kosong.")
        else:
            antrian = [self.data[i][0] for i in range(self.front, self.rear)]
            print("depan ->", " -> ".join(antrian), "<- belakang")


# ================= CLASS LINKED LIST =================
class LinkedList:
    def __init__(self):
        self.head = None

    def tambah(self, pnr, nama, rute, kursi):
        node = {"pnr": pnr, "nama": nama, "rute": rute, "kursi": kursi, "next": None}
        if self.head is None:
            self.head = node
        else:
            n = self.head
            while n["next"] is not None:
                n = n["next"]
            n["next"] = node
        return node

    def hapus(self, pnr):
        sebelum, n = None, self.head
        while n is not None:
            if n["pnr"] == pnr:
                if sebelum is None:
                    self.head = n["next"]
                else:
                    sebelum["next"] = n["next"]
                return n
            sebelum, n = n, n["next"]
        return None

    def semua(self):
        hasil, n = [], self.head
        while n is not None:
            hasil.append(n)
            n = n["next"]
        return hasil


# ================= CLASS BST =================
class BST:
    def __init__(self):
        self.akar = None

    def insert(self, kunci, data):
        self.akar = self._insert(self.akar, kunci, data)

    def _insert(self, akar, kunci, data):
        if akar is None:
            return {"kunci": kunci, "data": data, "kiri": None, "kanan": None}
        if kunci < akar["kunci"]:
            akar["kiri"] = self._insert(akar["kiri"], kunci, data)
        elif kunci > akar["kunci"]:
            akar["kanan"] = self._insert(akar["kanan"], kunci, data)
        return akar

    def cari(self, kunci, jalur):
        return self._cari(self.akar, kunci, jalur)

    def _cari(self, akar, kunci, jalur):
        if akar is None:
            return None
        jalur.append(akar["kunci"])
        if kunci == akar["kunci"]:
            return akar
        if kunci < akar["kunci"]:
            return self._cari(akar["kiri"], kunci, jalur)
        return self._cari(akar["kanan"], kunci, jalur)

    def inorder(self):
        return self._inorder(self.akar)

    def _inorder(self, akar):
        if akar is None:
            return []
        return self._inorder(akar["kiri"]) + [akar["data"]] + self._inorder(akar["kanan"])

    def isEmpty(self):
        return self.akar is None


# ================= CLASS GRAPH =================
class Graph:
    def __init__(self):
        self.graf = {}

    def tambahSisi(self, asal, tujuan, moda, harga, idJ, jam):
        self.graf.setdefault(asal, []).append((tujuan, moda, harga, idJ, jam))
        self.graf.setdefault(tujuan, [])

    def cariKota(self, nama):
        for kota in self.graf:
            if kota.lower() == nama.strip().lower():
                return kota
        return None

    def bfs(self, start):
        visited = {start}
        queue = deque([start])
        result = []
        while queue:
            node = queue.popleft()
            result.append(node)
            for sisi in self.graf[node]:
                neighbor = sisi[0]
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        return result

    def dijkstra(self, start, goal):
        dist = {node: float("inf") for node in self.graf}
        dist[start] = 0
        asalSisi = {}
        queue = [(0, start)]

        while queue:
            d, u = heapq.heappop(queue)
            if d > dist[u]:
                continue
            if u == goal:
                break
            for sisi in self.graf[u]:
                v, moda, w, idJ, jam = sisi
                new_dist = d + w
                if new_dist < dist[v]:
                    dist[v] = new_dist
                    asalSisi[v] = (u, sisi)
                    heapq.heappush(queue, (new_dist, v))

        if goal not in asalSisi:
            return None, None

        langkah, k = [], goal
        while k != start:
            langkah.insert(0, asalSisi[k])
            k = asalSisi[k][0]
        return langkah, dist[goal]


# ================= CLASS UTAMA: SISTEM BOOKING =================
class SistemBooking:
    def __init__(self):
        self.penumpang = LinkedList()          # Linked List
        self.petaPNR = {}                      # Map
        self.kursiTerisi = set()               # Set
        self.riwayat = Stack(50)               # Stack
        self.waiting = Queue(50)               # Queue
        self.graph = Graph()                   # Graph
        self.jadwalDB = []
        self.fileJadwal = os.path.join(BASE_DIR, "jadwal.txt")
        self.filePenumpang = os.path.join(BASE_DIR, "penumpang.txt")

    # ---------- Operasi penumpang (Linked List + Map + Set) ----------
    def tambahPenumpang(self, pnr, nama, rute, kursi):
        node = self.penumpang.tambah(pnr, nama, rute, kursi)
        self.petaPNR[pnr] = node
        self.kursiTerisi.add(kursi)

    def hapusPenumpang(self, pnr):
        n = self.penumpang.hapus(pnr)
        if n is not None:
            self.petaPNR.pop(pnr, None)
            self.kursiTerisi.discard(n["kursi"])
        return n

    # ---------- File ----------
    def muatData(self):
        if not os.path.exists(self.fileJadwal):
            with open(self.fileJadwal, "w") as f:
                f.write("101,Pesawat,Jakarta,Bali,08:00,1200000\n102,Pesawat,Jakarta,Bali,14:00,1500000\n"
                        "103,Pesawat,Jakarta,Surabaya,10:00,800000\n104,Kereta,Jakarta,Surabaya,06:00,400000\n"
                        "105,Kereta,Surabaya,Banyuwangi,13:00,200000\n106,Kapal,Banyuwangi,Bali,18:00,150000\n")
        if not os.path.exists(self.filePenumpang):
            with open(self.filePenumpang, "w") as f:
                f.write("PNR102,Budi,Jakarta-Bali,2B\nPNR105,Andi,Surabaya-Banyuwangi,4A\nPNR101,Siti,Jakarta-Surabaya,1C\n")
        with open(self.fileJadwal) as f:
            for baris in f:
                if baris.strip():
                    i, moda, asal, tujuan, jam, harga = baris.strip().split(",")
                    self.jadwalDB.append([int(i), moda, asal, tujuan, jam, int(harga)])
                    self.graph.tambahSisi(asal, tujuan, moda, int(harga), int(i), jam)

        with open(self.filePenumpang) as f:
            for baris in f:
                bagian = baris.strip().split(",")
                if len(bagian) == 4 and bagian[0] not in self.petaPNR:
                    self.tambahPenumpang(bagian[0], bagian[1], bagian[2], bagian[3].upper())

    def simpan(self):
        with open(self.filePenumpang, "w") as f:
            for p in self.penumpang.semua():
                f.write(p["pnr"] + "," + p["nama"] + "," + p["rute"] + "," + p["kursi"] + "\n")

    # ---------- Fungsi bantu ----------
    def kursiKosong(self):
        for baris in range(1, 6):
            for kolom in KOLOM:
                if str(baris) + kolom not in self.kursiTerisi:
                    return str(baris) + kolom
        return None

    def cetakKursi(self):
        print("Denah Kursi (O = kosong, X = terisi)")
        print("    A  B  C  D")
        for baris in range(1, 6):
            isi = ["X" if str(baris) + k in self.kursiTerisi else "O" for k in KOLOM]
            print(str(baris) + "  " + "  ".join(isi))

    def bookingBaru(self, nama, rute, kursi, catat=True):
        pnr = "PNR" + str(random.randint(100, 999))
        while pnr in self.petaPNR:
            pnr = "PNR" + str(random.randint(100, 999))
        self.tambahPenumpang(pnr, nama, rute, kursi)
        if catat:
            self.riwayat.push(("BOOKING", pnr, nama, rute, kursi))   # STACK: push
        self.simpan()
        return pnr

    def prosesWaiting(self):
        while not self.waiting.isEmpty() and self.kursiKosong() is not None:
            kursi = self.kursiKosong()
            data_antrian = self.waiting.dequeue()                    # QUEUE: dequeue
            if data_antrian is not None:
                nama, rute = data_antrian
                pnr = self.bookingBaru(nama, rute, kursi, False)
                print("[Queue]", nama, "keluar dari waiting list -> kursi", kursi, ", kode", pnr)

    @staticmethod
    def cetakJadwal(daftar):
        for j in daftar:
            print("[" + str(j[0]) + "]", j[1], "|", j[2], "->", j[3], "| Jam", j[4], "| Rp", format(j[5], ",.0f"))

    # ================= MENU 1: CARI & PESAN TIKET (SET) =================
    def menuPesan(self):
        print("===== Cari & Pesan Tiket =====")
        asal = input("Kota Asal (Contoh : Jakarta) : ").strip()
        tujuan = input("Kota Tujuan (Contoh : Bali) : ").strip()
        hasil = [j for j in self.jadwalDB if j[2].lower() == asal.lower() and j[3].lower() == tujuan.lower()]
        if len(hasil) == 0:
            print("Tidak ada rute langsung. Coba cek rute transit di menu 8.")
            return

        self.cetakJadwal(hasil)
        ids = [str(j[0]) for j in hasil]
        pilih = input("ID perjalanan yang dipesan : ").strip()
        while pilih not in ids:
            pilih = input("ID tidak ada di daftar, ulangi : ").strip()
        jadwal = [j for j in hasil if str(j[0]) == pilih][0]
        rute = jadwal[2] + "-" + jadwal[3]

        nama = input("Nama penumpang : ").strip().replace(",", " ")
        if nama == "":
            nama = "Penumpang"
        print("Harga tiket : Rp", format(jadwal[5], ",.0f"))

        self.cetakKursi()
        if len(self.kursiTerisi) >= TOTAL_KURSI:
            print("Kursi penuh.")
            if input("Masukkan ke waiting list? (y/n) : ").lower() == "y":
                self.waiting.enqueue((nama, rute))                   # QUEUE: enqueue
                print("[Queue]", nama, "masuk waiting list, antrian ke-" + str(self.waiting.jumlah()))
            return
        kursi = input("Pilih kursi (contoh 2B) : ").strip().upper()
        while kursi in self.kursiTerisi or kursi[:-1] not in ["1", "2", "3", "4", "5"] or kursi[-1:] not in KOLOM:
            kursi = input("Kursi tidak valid atau sudah terisi, ulangi : ").strip().upper()
        pnr = self.bookingBaru(nama, rute, kursi)
        print("Booking berhasil! Kode tiket :", pnr, "(kursi " + kursi + ")")

    # ================= MENU 2: LIHAT JADWAL & URUTKAN (BST) =================
    def menuJadwal(self):
        print("===== Lihat Jadwal & Urutkan Harga =====")
        print("Sebelum diurutkan:")
        self.cetakJadwal(self.jadwalDB)
        bst = BST()
        for j in self.jadwalDB:
            bst.insert((j[5], j[0]), j)
        print("Setelah diurutkan lewat BST (termurah dulu):")
        self.cetakJadwal(bst.inorder())

    # ================= MENU 3: VERIFIKASI KODE BOOKING (MAP) =================
    def menuVerifikasi(self):
        print("===== Verifikasi Kode Booking =====")
        kode = input("Kode booking (Contoh : PNR102) : ").strip().upper()
        if kode in self.petaPNR:
            p = self.petaPNR[kode]
            print("Ditemukan :", p["pnr"], "|", p["nama"], "|", p["rute"], "| kursi", p["kursi"])
        else:
            print("Kode booking tidak terdaftar")

    # ================= MENU 4: BATALKAN TIKET (LINKED LIST) =================
    def menuBatal(self):
        print("===== Batalkan Tiket =====")
        kode = input("Kode booking yang dibatalkan (Contoh : PNR102) : ").strip().upper()
        if kode not in self.petaPNR:
            print("Kode booking tidak terdaftar.")
            return
        p = self.petaPNR[kode]
        if input("Batalkan tiket " + p["nama"] + " (" + p["rute"] + ")? (y/n) : ").lower() != "y":
            return
        self.riwayat.push(("CANCEL", p["pnr"], p["nama"], p["rute"], p["kursi"]))   # STACK: push
        self.hapusPenumpang(kode)
        self.simpan()
        print("[Linked List] Node", kode, "dilepas: head ->",
              " -> ".join(n["pnr"] for n in self.penumpang.semua()), "-> None")
        self.prosesWaiting()

    # ================= MENU 5: UNDO / RIWAYAT (STACK) =================
    def menuUndo(self):
        print("===== Undo / Riwayat =====")
        if self.riwayat.isEmpty():
            print("Riwayat kosong.")
            return
        self.riwayat.display()
        if input("Undo aksi paling atas? (y/n) : ").lower() != "y":
            return
        data_undo = self.riwayat.pop()                               # STACK: pop
        if data_undo is not None:
            aksi, pnr, nama, rute, kursi = data_undo
            if aksi == "BOOKING":
                self.hapusPenumpang(pnr)
                print("Undo berhasil: booking", pnr, "dibatalkan.")
                self.prosesWaiting()
            elif kursi in self.kursiTerisi:
                print("Undo gagal: kursi", kursi, "sudah diambil orang lain.")
            else:
                self.tambahPenumpang(pnr, nama, rute, kursi)
                print("Undo berhasil: tiket", pnr, "dikembalikan.")
            self.simpan()

    # ================= MENU 6: WAITING LIST (QUEUE) =================
    def menuWaiting(self):
        print("===== Waiting List =====")
        self.waiting.display()
        if input("Demo: isi semua kursi kosong dengan penumpang dummy? (y/n) : ").lower() == "y":
            n = 0
            while self.kursiKosong() is not None:
                n += 1
                self.bookingBaru("Dummy" + str(n), "Jakarta-Bali", self.kursiKosong(), False)
            print(n, "penumpang dummy ditambahkan, kursi sekarang penuh.")

    # ================= MENU 7: PENUMPANG TERURUT (BST) =================
    def menuTree(self):
        print("===== Penumpang Terurut (BST) =====")
        bst = BST()
        for p in self.penumpang.semua():
            bst.insert(p["pnr"], p)
        if bst.isEmpty():
            print("Belum ada penumpang.")
            return
        print("Inorder (terurut berdasarkan PNR):")
        for p in bst.inorder():
            print(" ", p["pnr"], "|", p["nama"], "|", p["rute"], "| kursi", p["kursi"])
        kode = input("Cari PNR lewat BST (kosongkan untuk lewati) : ").strip().upper()
        if kode != "":
            jalur = []
            ketemu = bst.cari(kode, jalur)
            print("Jalur :", " -> ".join(jalur), "(ditemukan)" if ketemu else "(tidak ditemukan)")

    # ================= MENU 8: RUTE TERMURAH (GRAPH + DIJKSTRA + BFS) =================
    def menuRute(self):
        print("===== Rute Termurah (Graph) =====")
        a = self.graph.cariKota(input("Kota Asal : "))
        if not a:
            print("Kota asal tidak ditemukan.")
            return
        print("Kota yang dapat dijangkau dari", a, "(BFS):", " -> ".join(self.graph.bfs(a)))
        t = self.graph.cariKota(input("Kota Tujuan : "))
        if not t or a == t:
            print("Kota tujuan tidak valid.")
            return
        langkah, total = self.graph.dijkstra(a, t)
        if langkah is None:
            print("Rute tidak ditemukan.")
            return
        for asal, s in langkah:
            print(" ", asal, "->", s[0], "|", s[1], "| Rp", format(s[2], ",.0f"))
        print("  Total : Rp", format(total, ",.0f"))

    # ================= MENU UTAMA =================
    def run(self):
        self.muatData()
        while True:
            print("==== MULTI-MODAL TRANSPORTATION BOOKING SYSTEM =====")
            print("1. Cari & Pesan Tiket")
            print("2. Lihat Jadwal & Urutkan Harga")
            print("3. Verifikasi Kode Booking")
            print("4. Batalkan Tiket")
            print("5. Undo / Riwayat")
            print("6. Lihat Waiting List")
            print("7. Penumpang Terurut (BST)")
            print("8. Rute Termurah")
            print("9. Exit")

            pilihan = int(input("Masukkan Pilihan : "))

            if pilihan == 1:
                self.menuPesan()
            elif pilihan == 2:
                self.menuJadwal()
            elif pilihan == 3:
                self.menuVerifikasi()
            elif pilihan == 4:
                self.menuBatal()
            elif pilihan == 5:
                self.menuUndo()
            elif pilihan == 6:
                self.menuWaiting()
            elif pilihan == 7:
                self.menuTree()
            elif pilihan == 8:
                self.menuRute()
            elif pilihan == 9:
                print("Thankyou")
                break
            else:
                print("Invalid")


if __name__ == "__main__":
    SistemBooking().run()
