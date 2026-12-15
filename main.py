import subprocess
from ui.tools import customErrorMessage
from Browser.Navegation.LinkedIn import linkedInManager

def menu():
	try: 
		option = input("Presione ENTER para inicial la automatización...")
		linkedInManager()
	except KeyboardInterrupt:
		customErrorMessage("Al generar la navegación automatizada")

def main():
	subprocess.run(["cls"], shell=True)
	menu()
	
if __name__ == "__main__":
	main()
