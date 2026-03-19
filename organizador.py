import os
import shutil


pasta = os.path.expanduser("~/Downloads")


categorias = {
    "Imagens": [".jpeg", ".jpg", ".png", ".gif", ".webp"],
    "Documentos": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
    "Videos": [".mp4", ".avi", ".mov", ".mkv"],
    "Musicas": [".mp3", ".wav", ".ogg"],
    "Compactados": [".zip", ".rar", ".7z"],
}

for arquivo in os.listdir(pasta):
    caminho_arquivo = os.path.join(pasta, arquivo)

    if os.path.isdir(caminho_arquivo):
        continue

    extensao = os.path.splitext(arquivo)[1].lower()

    pasta_destino = "Outros"
    for categoria, extensoes in categorias.items():
        if extensao in extensoes:
            pasta_destino = categoria
            break

    caminho_destino = os.path.join(pasta, pasta_destino)
    os.makedirs(caminho_destino, exist_ok=True)

    try:
        shutil.move(caminho_arquivo, os.path.join(caminho_destino, arquivo))
        print(f"Movido: {arquivo} → {pasta_destino}/")
    except PermissionError:
        print(f"⚠️ Sem permissão para mover: {arquivo} — pulando...")

print("\n✅ Organização concluída!")
