
from database import (
    init_db,
    add_task,
    get_tasks,
    update_task,
    delete_task
)


def test_add_task(tmp_path):
    db = str(tmp_path / "test.db")

    init_db(db)
    add_task(
        "Belajar Python",
        "Mempelajari Streamlit",
        "2026-12-10",
        db
    )

    tasks = get_tasks(db_path=db)

    assert len(tasks) == 1
    assert tasks[0]["title"] == "Belajar Python"


def test_update_task(tmp_path):
    db = str(tmp_path / "test.db")

    init_db(db)
    add_task("Tugas Lama", "Deskripsi", "2026-12-10", db)

    task = get_tasks(db_path=db)[0]

    update_task(
        task["id"],
        "Tugas Baru",
        "Deskripsi Baru",
        "2026-12-12",
        "Selesai",
        db
    )

    updated = get_tasks(db_path=db)[0]

    assert updated["title"] == "Tugas Baru"
    assert updated["status"] == "Selesai"


def test_delete_task(tmp_path):
    db = str(tmp_path / "test.db")

    init_db(db)
    add_task("Tugas Hapus", "Deskripsi", "2026-12-10", db)

    task = get_tasks(db_path=db)[0]

    delete_task(task["id"], db)

    assert len(get_tasks(db_path=db)) == 0


def test_filter_task(tmp_path):
    db = str(tmp_path / "test.db")

    init_db(db)

    add_task("Tugas 1", "Deskripsi", "2026-12-10", db)
    add_task("Tugas 2", "Deskripsi", "2026-12-11", db)

    tasks = get_tasks(db_path=db)
    task_id = tasks[0]["id"]

    update_task(
        task_id,
        tasks[0]["title"],
        tasks[0]["description"],
        tasks[0]["deadline"],
        "Selesai",
        db
    )

    completed = get_tasks("Selesai", db)

    assert len(completed) == 1
    assert completed[0]["status"] == "Selesai"
