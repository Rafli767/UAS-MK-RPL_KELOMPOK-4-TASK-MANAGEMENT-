import streamlit as st
import streamlit.components.v1 as components
from datetime import date

from database import (
    init_db,
    add_task,
    get_tasks,
    update_task,
    delete_task
)

# Ikon (Set Akademik) - ubah di sini jika ingin mengganti
ICON_APP = "🎓"
ICON_ADD = "📌"
ICON_LIST = "📚"
ICON_EDIT = "✏️"
ICON_DELETE = "🧹"

# Penanda status tugas
ICON_DONE = "✅"
ICON_OVERDUE = "🚨"
ICON_TODAY = "⏰"
ICON_SOON = "⏳"
ICON_LATER = "📘"

# Konfigurasi halaman
st.set_page_config(
    page_title="Task Management",
    page_icon=ICON_APP,
    layout="wide"
)

# Palet warna (Indigo Fokus)
PRIMARY = "#4F46E5"
SOFT_BG = "#EEF2FF"
BORDER = "#C7D2FE"
TEXT = "#1E293B"
COLOR_TOTAL = "#4F46E5"
COLOR_PENDING = "#F59E0B"
COLOR_DONE = "#22C55E"

# CSS tambahan
st.markdown(
    f"""
    <style>
    /* Ukuran font dasar sedikit diperbesar */
    html {{
        font-size: 17px;
    }}

    /* Label kolom input (Nama Tugas, Deskripsi, Deadline, dst.) */
    [data-testid="stWidgetLabel"] p {{
        font-size: 1.05rem;
        font-weight: 600;
        color: {TEXT};
    }}

    /* Teks di dalam kolom input */
    input, textarea,
    [data-baseweb="select"] div {{
        font-size: 1.05rem !important;
    }}

    /* Teks biasa, keterangan, dan judul kartu tugas */
    [data-testid="stMarkdownContainer"] p {{
        font-size: 1.05rem;
    }}
    [data-testid="stExpander"] summary p {{
        font-size: 1.1rem;
        font-weight: 600;
    }}
    [data-testid="stCaptionContainer"] p {{
        font-size: 0.95rem;
    }}

    /* Skrip kecil (iframe tinggi 0) tidak boleh menambah jarak */
    [data-testid="stElementContainer"]:has(iframe[height="0"]) {{
        position: absolute;
        width: 0;
        height: 0;
        overflow: hidden;
    }}

    /* Sembunyikan ikon tautan di samping judul */
    [data-testid="stHeaderActionElements"] {{
        display: none;
    }}

    /* Tampilan saat daftar tugas kosong */
    .empty-state {{
        background: {SOFT_BG};
        border: 1px dashed {BORDER};
        border-radius: 14px;
        padding: 28px 20px;
        text-align: center;
    }}
    .empty-title {{
        font-size: 1.2rem;
        font-weight: 700;
        color: {PRIMARY};
    }}
    .empty-hint {{
        font-size: 1.05rem;
        color: {TEXT};
        margin-top: 4px;
    }}

    /* Footer */
    .app-footer {{
        text-align: center;
        font-size: 0.95rem;
        color: #64748B;
        padding: 4px 0 12px 0;
    }}

    /* Judul */
    h1, h2 {{
        color: {PRIMARY};
        font-weight: 700;
    }}

    /* Kartu statistik */
    [data-testid="stMetric"] {{
        background: {SOFT_BG};
        border-radius: 14px;
        padding: 18px 22px;
    }}
    [data-testid="stMetricLabel"] p {{
        font-size: 1.1rem;
        color: {TEXT};
    }}
    [data-testid="stMetricValue"] {{
        font-weight: 700;
    }}
    div[data-testid="stHorizontalBlock"] > div:nth-child(1) [data-testid="stMetricValue"] {{
        color: {COLOR_TOTAL};
    }}
    div[data-testid="stHorizontalBlock"] > div:nth-child(2) [data-testid="stMetricValue"] {{
        color: {COLOR_PENDING};
    }}
    div[data-testid="stHorizontalBlock"] > div:nth-child(3) [data-testid="stMetricValue"] {{
        color: {COLOR_DONE};
    }}

    /* Form */
    [data-testid="stForm"] {{
        background: {SOFT_BG};
        border: none;
        border-radius: 14px;
        padding: 20px;
    }}

    /* Kolom input dibuat putih agar terlihat jelas di dalam form */
    [data-baseweb="input"],
    [data-baseweb="base-input"],
    [data-baseweb="textarea"],
    [data-baseweb="select"] > div {{
        background-color: #FFFFFF !important;
        border-radius: 10px;
    }}
    [data-baseweb="textarea"] textarea {{
        background-color: #FFFFFF !important;
    }}
    [data-baseweb="input"],
    [data-baseweb="textarea"],
    [data-baseweb="select"] > div {{
        border: 1px solid {BORDER} !important;
    }}

    /* Kartu tugas */
    [data-testid="stExpander"] {{
        border: 1px solid {BORDER};
        border-radius: 12px;
    }}

    /* Tombol */
    .stButton > button, [data-testid="stFormSubmitButton"] > button {{
        border-radius: 10px;
        font-weight: 600;
    }}
    .stButton > button p, [data-testid="stFormSubmitButton"] > button p {{
        font-size: 1.05rem;
    }}
    [data-testid="stFormSubmitButton"] > button {{
        background: {PRIMARY};
        color: #FFFFFF;
        border: none;
    }}
    [data-testid="stFormSubmitButton"] > button p {{
        color: #FFFFFF !important;
    }}
    [data-testid="stFormSubmitButton"] > button:hover {{
        background: #4338CA;
        color: #FFFFFF;
    }}

    /* Tombol Edit (sekunder): putih dengan garis indigo */
    [data-testid="stFormSubmitButton"] > button[kind="secondaryFormSubmit"] {{
        background: #FFFFFF;
        border: 1.5px solid {PRIMARY};
    }}
    [data-testid="stFormSubmitButton"] > button[kind="secondaryFormSubmit"] p {{
        color: {PRIMARY} !important;
    }}
    [data-testid="stFormSubmitButton"] > button[kind="secondaryFormSubmit"]:hover {{
        background: {SOFT_BG};
    }}

    /* Tombol nonaktif */
    [data-testid="stFormSubmitButton"] > button:disabled {{
        opacity: 0.45;
    }}
    </style>
    """,
    unsafe_allow_html=True
)


def deadline_info(task):
    """Mengembalikan (ikon, keterangan) berdasarkan status dan deadline."""
    if task["status"] == "Selesai":
        return ICON_DONE, "Selesai"

    days_left = (date.fromisoformat(task["deadline"]) - date.today()).days

    if days_left < 0:
        return ICON_OVERDUE, f"Lewat deadline {abs(days_left)} hari"
    if days_left == 0:
        return ICON_TODAY, "Deadline hari ini"
    if days_left <= 3:
        return ICON_SOON, f"{days_left} hari lagi"
    return ICON_LATER, f"{days_left} hari lagi"


# Membuat database jika belum tersedia
init_db()

# Judul aplikasi
st.title(f"{ICON_APP} Task Management")
st.write("Aplikasi sederhana untuk mengelola tugas mahasiswa.")

st.divider()

# Statistik tugas
all_tasks = get_tasks()
total_tasks = len(all_tasks)

completed_tasks = sum(
    1 for task in all_tasks
    if task["status"] == "Selesai"
)

unfinished_tasks = total_tasks - completed_tasks

col1, col2, col3 = st.columns(3)

col1.metric("Total Tugas", total_tasks)
col2.metric("Belum Selesai", unfinished_tasks)
col3.metric("Selesai", completed_tasks)

# Peringatan tugas yang lewat deadline
overdue_count = sum(
    1 for task in all_tasks
    if task["status"] != "Selesai"
    and date.fromisoformat(task["deadline"]) < date.today()
)

if overdue_count:
    st.warning(f"Ada {overdue_count} tugas yang sudah lewat deadline.")

st.divider()

# Form menambahkan tugas
st.header(f"{ICON_ADD} Tambahkan Tugas")

# Pesan sukses ditampilkan setelah halaman dimuat ulang
if st.session_state.pop("task_added", False):
    st.success("Tugas berhasil ditambahkan!")

    # Pesan hilang otomatis saat Anda mulai mengisi form, atau setelah 6 detik
    components.html(
        """
        <script>
        const doc = window.parent.document;

        const hideMessage = () => {
            doc.querySelectorAll('[data-testid="stAlert"]').forEach((alert) => {
                if (alert.textContent.includes("berhasil ditambahkan")) {
                    const box = alert.closest('[data-testid="stElementContainer"]');
                    (box || alert).style.display = "none";
                }
            });
        };

        const onFocus = (event) => {
            if (event.target.closest('[data-testid="stForm"]')) {
                hideMessage();
                doc.removeEventListener("focusin", onFocus);
            }
        };

        if (window.parent.__hideAddMessage) {
            doc.removeEventListener("focusin", window.parent.__hideAddMessage);
        }
        window.parent.__hideAddMessage = onFocus;

        setTimeout(() => doc.addEventListener("focusin", onFocus), 1500);
        setTimeout(hideMessage, 6000);
        </script>
        """,
        height=0
    )

with st.form("add_task_form", clear_on_submit=True):
    title = st.text_input("Nama Tugas")
    description = st.text_area("Deskripsi Tugas")
    deadline = st.date_input("Deadline", value=date.today())

    submitted = st.form_submit_button("Simpan Tugas", type="primary")

    if submitted:
        if title.strip():
            add_task(
                title.strip(),
                description.strip(),
                deadline.isoformat()
            )

            st.session_state["task_added"] = True
            st.rerun()
        else:
            st.error("Nama tugas tidak boleh kosong.")

st.divider()

# Daftar tugas
st.header(f"{ICON_LIST} Daftar Tugas")

# Setelah tugas dihapus: tampilkan pesan dan kembali ke daftar tugas
if st.session_state.pop("task_updated", False):
    st.success("Tugas berhasil diperbarui!")

if st.session_state.pop("task_deleted", False):
    st.success("Tugas berhasil dihapus!")
    components.html(
        """
        <script>
        const heads = window.parent.document.querySelectorAll("h2");
        for (const h of heads) {
            if (h.textContent.includes("Daftar Tugas")) {
                h.scrollIntoView({ behavior: "smooth", block: "start" });
                break;
            }
        }
        </script>
        """,
        height=0
    )

status_filter = st.selectbox(
    "Filter berdasarkan status",
    ["Semua", "Belum Selesai", "Selesai"]
)

tasks = get_tasks(status_filter)

# Urutkan: tugas belum selesai dengan deadline terdekat (atau sudah lewat)
# di paling atas, tugas yang sudah selesai di bagian bawah
tasks = sorted(
    tasks,
    key=lambda t: (t["status"] == "Selesai", t["deadline"])
)

if not tasks:
    if status_filter == "Semua":
        empty_title = "📭 Belum ada tugas"
        empty_hint = "Tambahkan tugas pertama Anda lewat form di atas."
    else:
        empty_title = "📭 Tidak ada tugas"
        empty_hint = f"Belum ada tugas berstatus {status_filter}."

    st.markdown(
        f'''
        <div class="empty-state">
            <div class="empty-title">{empty_title}</div>
            <div class="empty-hint">{empty_hint}</div>
        </div>
        ''',
        unsafe_allow_html=True
    )
else:
    for task in tasks:
        icon, note = deadline_info(task)

        with st.expander(
            f"{icon} {task['title']} — {note}",
            expanded=st.session_state.get(f"editing_{task['id']}", False)
        ):
            st.write("**Deskripsi:**", task["description"])
            st.write("**Deadline:**", task["deadline"])

            if task["status"] == "Selesai":
                st.markdown(f"**Status:** :green[{task['status']}]")
            elif icon == ICON_OVERDUE:
                st.markdown(f"**Status:** :red[{task['status']} ({note})]")
            else:
                st.markdown(f"**Status:** :orange[{task['status']}]")

            st.divider()

            # Form edit tugas (terkunci sampai tombol Edit ditekan)
            edit_key = f"editing_{task['id']}"
            is_editing = st.session_state.get(edit_key, False)

            with st.form(f"edit_form_{task['id']}"):
                new_title = st.text_input(
                    "Nama Tugas",
                    value=task["title"],
                    key=f"title_{task['id']}",
                    disabled=not is_editing
                )

                new_description = st.text_area(
                    "Deskripsi",
                    value=task["description"] or "",
                    key=f"description_{task['id']}",
                    disabled=not is_editing
                )

                new_deadline = st.date_input(
                    "Deadline",
                    value=date.fromisoformat(task["deadline"]),
                    key=f"deadline_{task['id']}",
                    disabled=not is_editing
                )

                new_status = st.selectbox(
                    "Status",
                    ["Belum Selesai", "Selesai"],
                    index=(
                        1 if task["status"] == "Selesai" else 0
                    ),
                    key=f"status_{task['id']}",
                    disabled=not is_editing
                )

                btn_edit, btn_save, _ = st.columns([1, 1.6, 4])

                edit_button = btn_edit.form_submit_button(
                    f"{ICON_EDIT} Edit",
                    disabled=is_editing
                )

                update_button = btn_save.form_submit_button(
                    "Simpan Perubahan",
                    type="primary",
                    disabled=not is_editing
                )

                if edit_button:
                    st.session_state[edit_key] = True
                    st.rerun()

                if update_button:
                    if new_title.strip():
                        update_task(
                            task["id"],
                            new_title.strip(),
                            new_description.strip(),
                            new_deadline.isoformat(),
                            new_status
                        )

                        st.session_state[edit_key] = False
                        st.session_state["task_updated"] = True
                        st.rerun()
                    else:
                        st.error("Nama tugas tidak boleh kosong.")

            # Tombol hapus
            if st.button(
                f"{ICON_DELETE} Hapus Tugas",
                key=f"delete_{task['id']}"
            ):
                delete_task(task["id"])
                st.session_state["task_deleted"] = True
                st.rerun()

st.divider()

st.markdown(
    '<div class="app-footer">Task Management App | Oleh Kelompok 4</div>',
    unsafe_allow_html=True
)