
from app.crud import (
    create_mahasiswa,
    get_all_mahasiswa,
    update_mahasiswa,
    delete_mahasiswa
)


print("================================")
print("       TEST SECURECRUD")
print("================================")


# 1. CREATE
print("\n[1] TEST CREATE")

new_id = create_mahasiswa(
    "Budi Santoso",
    "20260001",
    "budi@email.com"
)

print("ID data baru:", new_id)


# 2. READ
print("\n[2] TEST READ")

data = get_all_mahasiswa()

for mahasiswa in data:
    print(mahasiswa)


# 3. UPDATE
print("\n[3] TEST UPDATE")

if new_id:
    result = update_mahasiswa(
        new_id,
        "Budi Santoso Updated",
        "20260002",
        "budi.updated@email.com"
    )

    print("Update berhasil:", result)


# 4. READ AFTER UPDATE
print("\n[4] TEST READ AFTER UPDATE")

data = get_all_mahasiswa()

for mahasiswa in data:
    if mahasiswa["id"] == new_id:
        print(mahasiswa)


# 5. DELETE
print("\n[5] TEST DELETE")

if new_id:
    result = delete_mahasiswa(new_id)

    print("Delete berhasil:", result)


# 6. READ AFTER DELETE
print("\n[6] TEST READ AFTER DELETE")

data = get_all_mahasiswa()

found = any(
    mahasiswa["id"] == new_id
    for mahasiswa in data
)

print("Data masih tersedia:", found)

print("\n================================")
print("       TEST SELESAI")
print("================================")
