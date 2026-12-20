# Drunken Goddess Reflux: Mod Bahasa Indonesia

Mod terjemahan Bahasa Indonesia buatan penggemar untuk *Drunken Goddess Reflux*. Semua 1.444 baris teks di 17 file lokalisasi sudah diterjemahkan penuh dengan gaya bahasa percakapan sehari-hari yang mengikuti kepribadian tiap karakter.

[Download Mod v1.0.0 (510 KB)](release/DrunkenGoddessReflux-IndoMod-v1.0.0.zip) · [Cara pasang](#cara-pasang-pengguna-steam) · [Contoh dialog](#contoh-dialog) · [Cakupan file](#cakupan-terjemahan)

<table>
  <tr>
    <td width="50%" align="center">
      <img src="screenshots/01-title-screen.png" alt="Menu utama Drunken Goddess Reflux dalam Bahasa Indonesia" width="100%" />
      <br />
      <sub>Menu utama dengan tombol Panduan Streaming dan navigasi Bahasa Indonesia.</sub>
    </td>
    <td width="50%" align="center">
      <img src="screenshots/02-bar-dialogue.png" alt="Obrolan bar dalam Bahasa Indonesia" width="100%" />
      <br />
      <sub>Obrolan bar: "Nuangin minuman bikin gelas makin berat, tapi meminumnya bikin hati makin ringan."</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="screenshots/03-battle-round.png" alt="Dialog ronde permainan dalam Bahasa Indonesia" width="100%" />
      <br />
      <sub>Dialog ronde: "Hihi. Lagi pengen ngelakuin itu bareng aku?"</sub>
    </td>
    <td width="50%" align="center">
      <img src="screenshots/04-scoreboard.png" alt="Papan skor dan reaksi karakter dalam Bahasa Indonesia" width="100%" />
      <br />
      <sub>Papan skor (FEMME vs KAMU) dan reaksi: "Ooh, panasnya enak banget!"</sub>
    </td>
  </tr>
</table>

## Contoh dialog

Terjemahan memakai sapaan aku-kamu dengan nada yang berubah mengikuti karakter (manja, jenaka, posesif, santun, sampai meracau saat mabuk).

| Kategori | Teks asli (EN) | Terjemahan mod (ID) |
| :--- | :--- | :--- |
| BarTalk | "I don't say that to just anyone, you know. I'm not some cheap demon." | "Aku nggak ngomong gitu ke sembarang orang, lho. Aku bukan iblis murahan." |
| BarTalk | "Ehehe! I just felt like saying your name. I looove you." | "Ehehe! Aku lagi pengen manggil kamu aja. Aku cinta baaanget sama kamu." |
| Battle | "Russian roulette, with Hell's liquor." | "Russian roulette, tapi pakai miras Neraka." |
| Battle | "So, which one do you want to finish you off?" | "Jadi, mau botol yang mana nih buat ngabisin kamu?" |
| Event | "I won't let you go home. We're together forever, okay?" | "Kamu nggak boleh pulang. Kita selamanya bareng ya, oke?" |
| UI | `Lock In` / `House Special` / `Drunken Deception` | `Kunci Pilihan` / `Spesial Bar` / `Tipu Daya Mabuk` |

## Cara pasang (pengguna Steam)

Mod ini berjalan dari folder `~mods` sehingga file asli game tetap utuh.

1. Unduh [release/DrunkenGoddessReflux-IndoMod-v1.0.0.zip](release/DrunkenGoddessReflux-IndoMod-v1.0.0.zip), lalu ekstrak isinya.
2. Buka Steam, masuk ke Library, klik kanan Drunken Goddess Reflux, pilih Manage, lalu klik Browse local files.
3. Buka folder `PUKEY_GODDESS_SHOT_TRICK\Content\Paks\`, lalu salin folder `~mods` ke dalamnya hingga strukturnya menjadi seperti ini:
   ```text
   PUKEY_GODDESS_SHOT_TRICK\
   └── Content\
       └── Paks\
           └── ~mods\
               ├── IndoMod_ID_P.pak
               ├── IndoMod_ID_P.ucas
               └── IndoMod_ID_P.utoc
   ```
4. Jalankan game dari Steam, buka Settings/Pengaturan, lalu pilih bahasa English. Mod ini menggantikan slot bahasa English ke Bahasa Indonesia menggunakan font bawaan `NotoSerif-Black`.

### Cara uninstall

Hapus folder `~mods` dari dalam `PUKEY_GODDESS_SHOT_TRICK\Content\Paks\`.

## Cakupan terjemahan

Seluruh 17 file `DA_LocalizeTextData_*` (1.444 baris) sudah dikemas ke format IoStore UE5 dan diverifikasi ulang lewat proses ekstrak kembali (`retoc to-zen` lalu `retoc to-legacy`).

<details>
<summary>Lihat daftar lengkap 17 file (1.444 baris)</summary>

| File | Jumlah baris | Isi |
| :--- | :---: | :--- |
| `DA_LocalizeTextData_Battle` | 235 | Dialog dan teks pertarungan minum |
| `DA_LocalizeTextData_BarTalk` | 200 | Obrolan santai dan fase lanjut di bar |
| `DA_LocalizeTextData_Event` | 200 | Adegan cerita, event, dan ending |
| `DA_LocalizeTextData_UI` | 169 | Menu utama, tombol, HUD, dan pengaturan |
| `DA_LocalizeTextData_Bar_Souls` | 162 | Dialog berbagai arketipe jiwa |
| `DA_LocalizeTextData_SoulsSkill` | 108 | Nama dan deskripsi skill jiwa |
| `DA_LocalizeTextData_Trick` | 72 | Kartu trik dan efek permainan |
| `DA_LocalizeTextData_Trophy` | 70 | Nama dan deskripsi pencapaian |
| `DA_LocalizeTextData_FamRule` | 38 | Aturan permainan dari Femme |
| `DA_LocalizeTextData_Item` | 38 | Nama dan deskripsi item |
| `DA_LocalizeTextData_Bar_Femme` | 36 | Sapaan dan interaksi awal Femme |
| `DA_LocalizeTextData_System` | 33 | Teks sistem, startup, dan konfirmasi |
| `DA_LocalizeTextData_EndingCall` | 26 | Panggilan dan teks akhir permainan |
| `DA_LocalizeTextData_Past` | 26 | Fragmen masa lalu |
| `DA_LocalizeTextData_Help` | 14 | Panduan bantuan dan tips |
| `DA_LocalizeTextData_Drink` | 12 | Daftar nama minuman |
| `DA_LocalizeTextData_DEMO` | 5 | Teks versi demo |
| **Total** | **1.444** | **Selesai** |

</details>

## Edit dan rebuild terjemahan

File JSON terjemahan ada di [translations/json_id/](translations/json_id) dan skrip build ada di [tools/mod_tool.py](tools/mod_tool.py).

1. Gunakan [retoc](https://github.com/trumank/retoc/releases) untuk mengekstrak aset `DA_LocalizeTextData_*` dari salinan game resmi milikmu:
   ```powershell
   retoc.exe to-legacy --no-shaders --no-script-objects -f DA_LocalizeTextData "<GAME_DIR>\PUKEY_GODDESS_SHOT_TRICK\Content\Paks" ".\unpacked"
   ```
2. Ubah teks di `translations/json_id/` sambil mempertahankan nama key, newline `\n`, dan placeholder `{0}`.
3. Bangun ulang dan kemas ke IoStore:
   ```powershell
   python tools/mod_tool.py build --unpacked .\unpacked --json-id .\translations\json_id --stage .\mod_stage
   retoc.exe to-zen --version UE5_7 .\mod_stage .\~mods\IndoMod_ID_P.utoc
   ```

## Catatan dan lisensi

Ini adalah mod buatan penggemar (unofficial) dan tidak berafiliasi dengan Alliance Arts Inc. Repository ini hanya berisi file patch teks Bahasa Indonesia di `~mods/`, JSON terjemahan, skrip build, dan tangkapan layar preview, tanpa menyertakan executable atau aset orisinal game. Untuk memainkannya, kamu perlu memiliki salinan resmi game di Steam.

Oleh [Alfarisiel](https://github.com/alfarisielhakim-beep). Lisensi [MIT](LICENSE).
