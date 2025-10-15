#!/usr/bin/env python3
import os
import json

DATABASE = "symlinks.json"

def carregar_symlinks():
    if os.path.exists(DATABASE):
        with open(DATABASE, "r") as f:
            return json.load(f)
    return []

def salvar_symlinks(symlinks):
    with open(DATABASE, "w") as f:
        json.dump(symlinks, f, indent=4)

def criar_symlink():
    orig = input("Digite o caminho do arquivo ou pasta original: ").strip()
    if not os.path.exists(orig):
        print("❌ Arquivo/pasta original não existe!")
        return

    dest = input("Digite o caminho do destino (pasta ou arquivo): ").strip()
    
    if os.path.isdir(dest):
        dest = os.path.join(dest, os.path.basename(orig))
    
    if os.path.exists(dest):
        print("❌ Já existe algo nesse destino!")
        return
    
    try:
        os.symlink(orig, dest)
        print(f"✅ Symlink criado: {dest} -> {orig}")
        symlinks = carregar_symlinks()
        symlinks.append({"origem": orig, "destino": dest})
        salvar_symlinks(symlinks)
    except Exception as e:
        print(f"❌ Falha ao criar symlink: {e}")

def listar_symlinks():
    symlinks = carregar_symlinks()
    if not symlinks:
        print("Nenhum symlink criado ainda.")
        return
    print("\n=== Symlinks Criados ===")
    for idx, s in enumerate(symlinks, 1):
        print(f"{idx}) {s['destino']} -> {s['origem']}")
    print("========================\n")

def deletar_symlink():
    symlinks = carregar_symlinks()
    if not symlinks:
        print("Nenhum symlink criado ainda.")
        return

    print("\n=== Symlinks Criados ===")
    for idx, s in enumerate(symlinks, 1):
        print(f"{idx}) {s['destino']} -> {s['origem']}")
    print("========================")

    escolha = input("Escolha o número do symlink para deletar (ou 'c' para cancelar): ").strip()
    if escolha.lower() == "c":
        print("Operação cancelada.")
        return

    try:
        idx = int(escolha) - 1
        if idx < 0 or idx >= len(symlinks):
            print("❌ Número inválido!")
            return

        # Deleta o symlink do sistema
        destino = symlinks[idx]["destino"]
        if os.path.islink(destino):
            os.unlink(destino)
            print(f"✅ Symlink deletado: {destino}")
        else:
            print(f"⚠️ Destino não é um symlink: {destino}")

        # Remove da lista e salva
        del symlinks[idx]
        salvar_symlinks(symlinks)

    except ValueError:
        print("❌ Entrada inválida!")

def main():
    while True:
        print("=== Gerenciador de Symlinks ===")
        print("1) Criar symlink")
        print("2) Listar symlinks criados")
        print("3) Deletar symlink")
        print("4) Sair")
        escolha = input("Escolha uma opção: ").strip()

        if escolha == "1":
            criar_symlink()
        elif escolha == "2":
            listar_symlinks()
        elif escolha == "3":
            deletar_symlink()
        elif escolha == "4":
            print("Saindo...")
            break
        else:
            print("Opção inválida, tente novamente.\n")

if __name__ == "__main__":
    main()
