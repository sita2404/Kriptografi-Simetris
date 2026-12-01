from app.crud import create_mahasiswa

result = create_mahasiswa(
    "Arsita Rahmawati",
    "20260099",
    "arsita@example.com"
)

print("Hasil penyimpanan:", result)