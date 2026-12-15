from Browser.Playwrith import Playwright
from ui.tools import customErrorMessage, enterInput
import subprocess

def navegation():
	"TODO: Errores de logeo, validar info y ver errores del sistema"
	"TODO: Manejo carga de página antes del click al iniciar sesión"
	mail = ""
	password = ""
	try:
		with Playwright(headless=False) as pw:
			subprocess.run(["cls"], shell=True)
			pw.goto("https://www.linkedin.com/login/es?fromSignIn=true&trk=guest_homepage-basic_nav-header-signin")
			pw.inputById("_R_e3ppth79phij2j96_", mail, "Ingresando Correo")
			pw.inputById("_R_1lppth79phij2j96_", password, "Ingresando Password")
			pw.clickById("_R_1lppth79phij2j96_", "Despalomeando sesión iniciada")
			pw.clickByTextButton("Iniciar sesión", "Clickeando botón Iniciar sesión")
			pw.waitForUrl("https://www.linkedin.com/feed/")
			pw.goto("https://www.linkedin.com/jobs/")
			pw.waitForUrl("https://www.linkedin.com/jobs/")
			pw.inputByIdAndEnter("_r_6_", "Python", "Buscando por Python")
			pw.waitForUrl("**/jobs/search-results/?currentJobId=**")
			#Custom
			filtros = pw.page.locator("#JobsSearchFilters")
			filtros.locator("label", has_text="Solicitud sencilla").first.click()
			print("[Custom] Clickeando label Solicitud Sensilla")
			#EndCustom
			pw.waitForUrl("**f_AL=true**")
			enterInput()
			return True
		
	except Exception as e:
		subprocess.run(["cls"], shell=True)
		print(e)
		input("Enter...")
		return False


def linkedInManager():
	status = navegation()
	if not status:
		customErrorMessage("Al intentar logearse")
		return

