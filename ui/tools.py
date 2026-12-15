import subprocess

def enterInput():
	input("Presione ENTER para continuar...")

def customErrorMessage(text):
	subprocess.run("cls", shell=True)
	print(f"[ERROR] {text}.")
	enterInput()
