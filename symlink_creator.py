#!/usr/bin/env python3
import os
import pathlib

# Lista de symlinks criados (para o menu listar)
symlinks_criados = []

def limpar_tela():
    os.system("clear")  # limpa o terminal Linux

def criar_symlink():
    limpar_tela()
    print("=== Criar Symlink ===")
    origem = input("Digite o caminho do arquivo ou pasta original: ").strip()
    destino = input("Digite o caminho do destino do symlink: ").strip()

    origem_path = pathlib.Path(origem).expanduser()
    destino_path = pathlib.Path(destino).expanduser()

    if not origem_path.exists():
        print("❌ O arquivo ou pasta original não existe!")
        input("Pressione Enter para continuar...")
        return

    if destino_path.exists():
        print("❌ Já existe algo nesse destino!")
        input("Pressione Enter para continuar...")
        return

    try:
        os.symlink(origem_path, destino_path)
        print(f"✅ Symlink criado: {destino_path} → {origem_path}")
        symlinks_criados.append((destino_path, origem_path))
    except Exception as e:
        print(f"❌ Erro ao criar symlink: {e}")

    input("Pressione Enter para continuar...")

def listar_symlinks():
    limpar_tela()
    print("=== Symlinks Criados ===")
    if not symlinks_criados:
        print("Nenhum symlink criado ainda.")
    else:
        for i, (dest, orig) in enumerate(symlinks_criados, start=1):
            print(f"{i}) {dest} → {orig}")
    input("Pressione Enter para continuar...")

def deletar_symlink():
    limpar_tela()
    print("=== Deletar Symlink ===")
    if not symlinks_criados:
        print("Nenhum symlink para deletar.")
        input("Pressione Enter para continuar...")
        return

    for i, (dest, orig) in enumerate(symlinks_criados, start=1):
        print(f"{i}) {dest} → {orig}")

    escolha = input("Digite o número do symlink que deseja deletar: ").strip()
    if not escolha.isdigit() or int(escolha) < 1 or int(escolha) > len(symlinks_criados):
        print("❌ Opção inválida!")
        input("Pressione Enter para continuar...")
        return

    index = int(escolha) - 1
    destino_path, _ = symlinks_criados[index]
    try:
        destino_path.unlink()
        print(f"✅ Symlink deletado: {destino_path}")
        symlinks_criados.pop(index)
    except Exception as e:
        print(f"❌ Erro ao deletar symlink: {e}")

    input("Pressione Enter para continuar...")

def menu():
    while True:
        limpar_tela()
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
            limpar_tela()
            print("Saindo...")
            break
        else:
            print("❌ Opção inválida!")
            input("Pressione Enter para continuar...")

if __name__ == "__main__":
    menu()
