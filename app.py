import streamlit as st

# --- 1. KONFIGURASI HALAMAN & TEMA ---
st.set_page_config(
    page_title="Sehat & Produktif Dashboard",
    page_icon="🌿",
    layout="wide",
)

# Custom CSS untuk mempercantik tampilan (Card Style & Warna)
st.markdown("""
    <style>
    /* Mengubah background utama */
    .main {
        background-color: #f0f4f2;
    }
    /* Style untuk card/container */
    div.stButton > button:first-child {
        background-color: #10b981;
        color: white;
        border-radius: 10px;
        border: none;
        height: 3em;
        width: 100%;
        transition: 0.3s;
    }
    div.stButton > button:hover {
        background-color: #059669;
        color: white;
        border: none;
    }
    /* Card Container */
    .css-1r6slb0, .stBox {
        background-color: white;
        padding: 2rem;
        border-radius: 15px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
    }
    h1, h2, h3 {
        color: #064e3b;
        font-family: 'Inter', sans-serif;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 2. INISIALISASI DATA ---
if "todos" not in st.session_state:
    st.session_state.todos = []

# --- 3. SIDEBAR ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3062/3062634.png", width=100)
    st.title("User Profile")
    nama = st.text_input("Nama Anda:", value="Teman")
    st.divider()
    st.subheader("Mood Hari Ini")
    mood_val = st.select_slider(
        "Bagaimana perasaanmu?",
        options=["😢", "😐", "🙂", "😁", "🚀"]
    )
    st.write(f"Status: **{mood_val}**")

# --- 4. HEADER UTAMA ---
st.title(f"🌿 Dashboard Harian {nama}")
st.write("Kelola kesehatan dan tugas Anda dengan lebih elegan.")

# --- 5. DASHBOARD METRICS (Ringkasan) ---
col_m1, col_m2, col_m3 = st.columns(3)
with col_m1:
    st.metric(label="Status Mood", value=mood_val)
with col_m2:
    total_tugas = len(st.session_state.todos)
    st.metric(label="Total Tugas", value=total_tugas)
with col_m3:
    # Contoh status statis untuk estetika
    st.metric(label="Fokus", value="85%", delta="5%")

st.divider()

# --- 6. LAYOUT TABS ---
tab1, tab2, tab3 = st.tabs(["🏥 Kalkulator Kesehatan", "💧 Water Tracker", "✅ Task Manager"])

# --- TAB 1: KESEHATAN ---
with tab1:
    st.header("Kalkulator BMI")
    c1, c2 = st.columns([1, 1])
    with c1:
        berat = st.number_input("Berat (kg)", min_value=1.0, value=70.0)
    with c2:
        tinggi = st.number_input("Tinggi (cm)", min_value=1.0, value=170.0)
    
    if st.button("Analisis Sekarang"):
        bmi = berat / ((tinggi/100)**2)
        st.subheader(f"BMI Anda: {bmi:.1f}")
        if bmi < 18.5: st.info("Underweight")
        elif 18.5 <= bmi < 25: st.success("Normal & Sehat!")
        else: st.warning("Overweight")

# --- TAB 2: AIR MINUM ---
with tab2:
    st.header("Konsumsi Air Harian")
    target = 8
    gelas = st.number_input("Jumlah Gelas (250ml)", min_value=0, max_value=20, value=0)
    
    # Progress Bar Visual
    persen = min(gelas / target, 1.0)
    st.progress(persen)
    
    st.write(f"Progress: {int(persen*100)}% dari target 8 gelas.")
    
    if gelas >= target:
        st.balloons()
        st.success("Target Tercapai! Tubuh Anda terhidrasi dengan baik.")

# --- TAB 3: PRODUKTIVITAS ---
with tab3:
    st.header("Daftar Tugas")
    
    # Perbaikan: Menggunakan st.form agar input data tersimpan dengan benar saat tombol diklik
    with st.form(key="my_todo_form", clear_on_submit=True):
        tugas_input = st.text_input("Apa yang ingin kamu kerjakan hari ini?")
        submit_button = st.form_submit_button("Tambah ke Daftar")
        
        if submit_button and tugas_input:
            st.session_state.todos.append({"task": tugas_input, "done": False})
            st.rerun() # Memaksa aplikasi refresh agar tugas baru langsung muncul

    st.write("---")
    
    # Menampilkan tugas jika ada
    if st.session_state.todos:
        for i, t in enumerate(st.session_state.todos):
            col_t1, col_t2 = st.columns([0.8, 0.2])
            with col_t1:
                # Jika sudah selesai, teks akan dicoret
                if t['done']:
                    st.markdown(f"~~{i+1}. {t['task']}~~")
                else:
                    st.markdown(f"**{i+1}. {t['task']}**")
            with col_t2:
                # Checkbox untuk menandai selesai
                status = st.checkbox("Selesai", key=f"check_{i}", value=t['done'])
                if status != t['done']:
                    st.session_state.todos[i]['done'] = status
                    st.rerun()
        
        st.write("---")
        if st.button("Bersihkan Tugas Selesai"):
            st.session_state.todos = [t for t in st.session_state.todos if not t['done']]
            st.rerun()
    else:
        st.caption("Belum ada tugas hari ini. Tulis tugas baru di atas!")

# --- 7. FOOTER ---
st.markdown("---")
st.caption(f"© 2026 Healthify App | Dibuat dengan ❤️ menggunakan Streamlit")