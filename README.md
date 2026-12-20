<div align="center">

# 🍷 Drunken Goddess Reflux — Mod Bahasa Indonesia

**Terjemahan fan-made Bahasa Indonesia lengkap (1.444 baris) yang natural, ekspresif, dan bebas rasa Google Translate.**

<p>
  <img src="https://img.shields.io/badge/Unreal%20Engine-5.8-0E1128?style=flat-square&logo=unrealengine" alt="Unreal Engine 5.8" />
  <img src="https://img.shields.io/badge/Steam-Compatible-171A21?style=flat-square&logo=steam" alt="Steam Compatible" />
  <img src="https://img.shields.io/badge/Terjemahan-100%25%20(1.444%20Baris)-E91E63?style=flat-square" alt="100% Translated" />
  <img src="https://img.shields.io/badge/Versi-v1.0.0-blue?style=flat-square" alt="Version 1.0.0" />
  <img src="https://img.shields.io/badge/License-MIT-green?style=flat-square" alt="MIT License" />
</p>

<p>
  <a href="release/DrunkenGoddessReflux-IndoMod-v1.0.0.zip"><strong>⬇️ Download Mod (v1.0.0 — 510 KB)</strong></a>
  &nbsp;·&nbsp;
  <a href="#-cara-pasang-pengguna-steam">Cara Pasang</a>
  &nbsp;·&nbsp;
  <a href="#-preview-in-game">Preview</a>
  &nbsp;·&nbsp;
  <a href="#-gaya-terjemahan-nggak-kaku">Contoh Dialog</a>
</p>

<br />

<img src="screenshots/01-title-screen.png" alt="Drunken Goddess Reflux Menu Utama Bahasa Indonesia" width="100%" />

</div>

---

## ✨ Preview In-Game

<table>
  <tr>
    <td width="50%" align="center">
      <img src="screenshots/01-title-screen.png" alt="Menu Utama dan UI Bahasa Indonesia" width="100%" />
      <br />
      <sub><strong>Menu Utama & UI</strong> — seluruh tombol, navigasi, dan pengaturan diterjemahkan rapi.</sub>
    </td>
    <td width="50%" align="center">
      <img src="screenshots/02-dialogue-natural.png" alt="Dialog Natural dan Ekspresif Bahasa Indonesia" width="100%" />
      <br />
      <sub><strong>Dialog Natural</strong> — gaya bahasa luwes sesuai kepribadian karakter, tidak kaku.</sub>
    </td>
  </tr>
</table>

---

## 💬 Gaya Terjemahan (Nggak Kaku)

Mod ini menerjemahkan ulang **100% teks game** memakai gaya bahasa Indonesia **aku–kamu** yang santai, ekspresif, dan sesuai suasana bar iblis di *Drunken Goddess Reflux*. Setiap karakter punya nada bicara sendiri (manja, jenaka, posesif, santun, hingga meracau saat mabuk).

| Kategori | Teks Asli (EN) | Terjemahan Mod (ID) |
| :--- | :--- | :--- |
| **BarTalk** | *"I don't say that to just anyone, you know. I'm not some cheap demon."* | *"Aku nggak ngomong gitu ke sembarang orang, lho. Aku bukan iblis murahan."* |
| **BarTalk** | *"Ehehe! I just felt like saying your name. I looove you."* | *"Ehehe! Aku lagi pengen manggil kamu aja. Aku cinta baaanget sama kamu."* |
| **Battle** | *"Russian roulette, with Hell's liquor."* | *"Russian roulette, tapi pakai miras Neraka."* |
| **Battle** | *"So, which one do you want to finish you off?"* | *"Jadi, mau botol yang mana nih buat ngabisin kamu?"* |
| **Event** | *"I won't let you go home. We're together forever, okay?"* | *"Kamu nggak boleh pulang. Kita selamanya bareng ya, oke?"* |
| **UI** | `Lock In` · `House Special` · `Drunken Deception` | `Kunci Pilihan` · `Spesial Bar` · `Tipu Daya Mabuk` |

---

## 🚀 Cara Pasang (Pengguna Steam)

> Mod ini **tidak mengubah file asli game**. Aman dipasang dan gampang dilepas kapan saja.

1. **Download mod:** ambil [`release/DrunkenGoddessReflux-IndoMod-v1.0.0.zip`](release/DrunkenGoddessReflux-IndoMod-v1.0.0.zip), lalu ekstrak.
2. **Buka folder instalasi Steam:**
   - Buka **Steam** → **Library**
   - Klik kanan **Drunken Goddess Reflux** → **Manage** → **Browse local files**
3. **Salin folder `~mods`:**
   - Masuk ke folder `PUKEY_GODDESS_SHOT_TRICK\Content\Paks\`
   - Paste folder `~mods` ke dalamnya sehingga struktur akhirnya menjadi:
     ```text
     PUKEY_GODDESS_SHOT_TRICK\
     └── Content\
         └── Paks\
             └── ~mods\
                 ├── IndoMod_ID_P.pak
                 ├── IndoMod_ID_P.ucas
                 └── IndoMod_ID_P.utoc
     ```
4. **Aktifkan di dalam game:**
   - Jalankan game lewat Steam seperti biasa.
   - Masuk ke **Settings / Pengaturan**, lalu pilih bahasa **English**.
   - Mod ini menggantikan slot bahasa *English* menjadi **Bahasa Indonesia** (menggunakan font bawaan `NotoSerif-Black`).

### 🗑️ Cara Uninstall
Hapus saja folder `~mods` dari dalam `PUKEY_GODDESS_SHOT_TRICK\Content\Paks\`.

---

## 📦 Cakupan Terjemahan

Semua **17 file** `DA_LocalizeTextData_*` (**1.444 baris**) sudah diterjemahkan penuh dan terverifikasi round-trip IoStore (`retoc to-zen` → `to-legacy`).

<details>
<summary><strong>Lihat daftar lengkap 17 file (1.444 baris)</strong></summary>

| File | Jumlah Baris | Isi |
| :--- | :---: | :--- |
| `DA_LocalizeTextData_Battle` | 235 | Dialog & teks pertarungan minum |
| `DA_LocalizeTextData_BarTalk` | 200 | Obrolan santai & fase lanjut di bar |
| `DA_LocalizeTextData_Event` | 200 | Adegan cerita, event, dan ending |
| `DA_LocalizeTextData_UI` | 169 | Menu utama, tombol, HUD, pengaturan |
| `DA_LocalizeTextData_Bar_Souls` | 162 | Dialog berbagai arketipe jiwa |
| `DA_LocalizeTextData_SoulsSkill` | 108 | Nama & deskripsi skill jiwa |
| `DA_LocalizeTextData_Trick` | 72 | Kartu trik & efek permainan |
| `DA_LocalizeTextData_Trophy` | 70 | Nama & deskripsi pencapaian |
| `DA_LocalizeTextData_FamRule` | 38 | Aturan permainan dari Femme |
| `DA_LocalizeTextData_Item` | 38 | Nama & deskripsi item |
| `DA_LocalizeTextData_Bar_Femme` | 36 | Sapaan & interaksi awal Femme |
| `DA_LocalizeTextData_System` | 33 | Teks sistem, startup, konfirmasi |
| `DA_LocalizeTextData_EndingCall` | 26 | Panggilan & teks akhir permainan |
| `DA_LocalizeTextData_Past` | 26 | Fragmen masa lalu |
| `DA_LocalizeTextData_Help` | 14 | Panduan bantuan & tips |
| `DA_LocalizeTextData_Drink` | 12 | Daftar nama minuman |
| `DA_LocalizeTextData_DEMO` | 5 | Teks versi demo |
| **Total** | **1.444** | **100% selesai** |

</details>

---

## 🛠️ Edit & Rebuild Terjemahan

Seluruh sumber terjemahan tersedia terbuka dalam format JSON di [`translations/json_id/`](translations/json_id) dan skrip build di [`tools/mod_tool.py`](tools/mod_tool.py).

Jika ingin memperbaiki gaya bahasa atau ikut berkontribusi:

1. Siapkan [`retoc`](https://github.com/trumank/retoc/releases) untuk mengekstrak file `DA_LocalizeTextData_*` dari salinan game resmi milikmu:
   ```powershell
   retoc.exe to-legacy --no-shaders --no-script-objects -f DA_LocalizeTextData "<GAME_DIR>\PUKEY_GODDESS_SHOT_TRICK\Content\Paks" ".\unpacked"
   ```
2. Edit file JSON di `translations/json_id/` (pastikan key, `\n`, dan placeholder `{0}` tetap sama).
3. Bangun ulang & kemas ke IoStore:
   ```powershell
   python tools/mod_tool.py build --unpacked .\unpacked --json-id .\translations\json_id --stage .\mod_stage
   retoc.exe to-zen --version UE5_7 .\mod_stage .\~mods\IndoMod_ID_P.utoc
   ```

> **Tip:** Setelah perbaikan di `v1.0.0`, tombol *Panduan Streaming* di menu utama sudah diperbaiki kapitalisasinya (`panduan streaming` → `Panduan Streaming`).

---

## ⚠️ Disclaimer

- Ini adalah mod lokalisasi **buatan penggemar (unofficial)** dan tidak berafiliasi dengan pengembang maupun penerbit resmi (*Alliance Arts Inc.*).
- Repository ini **tidak menyertakan** file executable, binary, maupun aset orisinal game — hanya patch teks lokalisasi Bahasa Indonesia (`.pak/.ucas/.utoc` di `~mods/`), JSON terjemahan, skrip build, dan tangkapan layar preview.
- Untuk memainkan mod ini, kamu wajib memiliki salinan resmi game di **Steam**.

---

<div align="center">
  <sub>Dibuat dengan ❤️ oleh <a href="https://github.com/alfarisielhakim-beep">Alfarisiel</a> · Lisensi <a href="LICENSE">MIT</a></sub>
</div>
