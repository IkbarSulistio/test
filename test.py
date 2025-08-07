import streamlit as st
import time

st.set_page_config(page_title="Untuk Kamu yang Spesial 💌", layout="centered")

st.title("💖 Untuk Kamu yang Spesial...")
st.subheader("Sebuah surat & beberapa lagu... cuma buat kamu 😊")

# Animasi ketik surat
def typewriter(text, delay=0.03):
    for char in text:
        st.write(char, end="")
        time.sleep(delay)

with st.expander("📜 Buka Suratnya"):
    surat = """
Hai kamu 👋,

Aku cuma mau bilang sesuatu yang mungkin nggak bisa aku sampaikan langsung...

Kamu itu unik, dan setiap kali ngobrol sama kamu, rasanya hari jadi lebih ringan.  
Entah kenapa, kamu selalu berhasil bikin aku senyum — bahkan dari hal-hal kecil.

Aku nggak tahu ini akan jadi apa...  
Tapi aku tahu, aku senang kenal kamu, dan itu cukup buat aku tulis ini semua.

Kalau kamu baca ini sampai akhir...

Berarti...  
Kamu juga penasaran, ya? 😄

So... thank you for being you.

– dari seseorang yang diam-diam suka kamu 🌸
"""
    for line in surat.split('\n'):
        st.write(line)
        time.sleep(0.4)

st.markdown("---")
st.subheader("🎶 3 Lagu yang Mengingatkanku Padamu")

lagu_list = [
    {
        "judul": "Can't Take My Eyes Off You – Lauryn Hill",
        "cerita": "Karena setiap kali kamu muncul, lagu ini otomatis muter di kepala 😳",
        "link": "https://www.youtube.com/watch?v=WVXGC896Jdw"
    },
    {
        "judul": "Falling Like The Stars – James Arthur",
        "cerita": "Liriknya kayak doaku saat lihat senyum kamu...",
        "link": "https://www.youtube.com/watch?v=YkGRLM5gL6U"
    },
    {
        "judul": "Put Your Head On My Shoulder – Paul Anka",
        "cerita": "Old school, tapi vibes-nya cocok sama kamu — manis & tenang 💕",
        "link": "https://www.youtube.com/watch?v=GEJxxkYvZqk"
    }
]

for lagu in lagu_list:
    with st.container():
        st.markdown(f"**🎵 {lagu['judul']}**")
        st.write(lagu['cerita'])
        st.markdown(f"[🔗 Dengar di YouTube]({lagu['link']})")
        st.markdown("---")

st.success("Terima kasih udah baca semuanya 💌")
st.caption("– Dibuat pakai Streamlit oleh seseorang yang (mungkin) naksir kamu 🤭")
