import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def before_all(context):
    chrome_options = Options()
    #chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--window-size=1440,900")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    context.browser = webdriver.Chrome(options=chrome_options)
    context.browser.implicitly_wait(10)
    context.browser.get("https://vocagame.com")

def after_all(context):
    context.browser.quit()