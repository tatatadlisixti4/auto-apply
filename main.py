from Browser.Playwrith import Playwright
import subprocess

def menu():
	try: 
		option = input("Presione ENTER para inicial la automatización...")
		
	except KeyboardInterrupt:
		subprocess.run("cls", shell=True)
		print("")


def main():
	subprocess.run(["cls"], shell=True)
	menu()
	with Playwright(headless=False) as pw:
		pw.goto("https://www.google.com")
	
if __name__ == "__main__":
	main()
