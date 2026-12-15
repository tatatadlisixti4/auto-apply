from playwright.sync_api import sync_playwright

class Playwright:
	def __init__(self, headless : bool = False):
		self._pw = None
		self.headless = headless
		self.browser = None
		self.context = None
		self.page = None

	def launch(self):
		if self.browser is not None:
			return
		self._pw = sync_playwright().start()
		self.browser = self._pw.chromium.launch(
			headless = self.headless
		)
		self.context = self.browser.new_context()
		self.page = self.browser.new_page()

	def goto(self, url: str):
		if self.page is None:
			return
		print(f"[GoTo] {url}")
		self.page.goto(url, wait_until="domcontentloaded")
		print("[Esperando] a que algunos elementos se rendericen...")
		self.page.wait_for_timeout(1000)

	def inputById(self, id: str, text: str, descripcion):
		if self.page is None:
			return
		print(f"[InputById] 'id' {descripcion}")
		self.page.wait_for_selector(f"#{id}")
		self.page.locator(f"#{id}").fill(text)

	def inputByIdAndEnter(self, id: str, text: str, descripcion):
		if self.page is None:
			return
		print(f"[InputById] 'id' {descripcion}")
		self.page.wait_for_selector(f"#{id}")
		locator = self.page.locator(f"#{id}")
		locator.fill(text)
		locator.press("Enter")
		
	def clickById(self, id, descripcion):
		if self.page is None:
			return
		print(f"[ClickById] {id} {descripcion}")
		self.page.wait_for_selector(f"#{id}")
		self.page.locator(f"#{id}").click()

	def clickByTextLabel(self, text, descripcion):
		if self.page is None:
			return
		print(f"[ClickByTextLabel] '{text}' {descripcion}")
		button = self.page.get_by_label(text).check(force=True)
		button.wait_for()
		button.click()
		
	def clickByTextButton(self, text, descripcion):
		if self.page is None:
			return
		print(f"[ClickByTextButton] '{text}' {descripcion}")
		button = self.page.get_by_role("button", name=text, exact=True)
		button.wait_for()
		button.click()

	

	def waitForUrl(self, url):
		if self.page is None:
			return
		print(f"[WaitForUrl] {url}")
		self.page.wait_for_url(url, timeout=30000)
		
	def exit(self):
		if self.context is not None:
			self.context.close()
			self.context = None

		if self.browser is not None:
			self.browser.close()
			self.browser = None
		if self._pw is not None:
			self._pw.stop()
			self._pw = None

	def __enter__(self):
		self.launch()
		return self

	def __exit__(self, exc_type, exc_val, exc_tb):
		self.exit()
