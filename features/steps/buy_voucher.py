import os
from behave import *
from selenium.webdriver.common.by import By
from locators import locator
from time import sleep

@when(u'User clicks voucher roblox')
def step_impl(context):
    sleep(5)
    roblox = context.browser.find_element(By.XPATH,"//a[@aria-label='Roblox']")
    context.browser.execute_script("arguments[0].scrollIntoView(true);",roblox)
    roblox.click()
    sleep(5)

@when(u'User clicks gift roblox 50000')
def step_impl(context):
    context.browser.implicitly_wait(10)
    context.browser.find_element(By.XPATH,locator.gift_roblox_50000).click()

@when(u'User clicks qris')
def step_impl(context):
    context.browser.implicitly_wait(10)
    context.browser.find_element(By.XPATH,locator.button_qris).click()
    context.browser.implicitly_wait(10)
    context.browser.find_element(By.XPATH,locator.qris).click()

@when(u'User clicks Buy')
def step_impl(context):
    context.browser.implicitly_wait(10)
    context.browser.find_element(By.XPATH,locator.button_buy).click()

@then(u'Success buy voucher and success notification appears')
def step_impl(context):
    context.browser.implicitly_wait(10)
    context.browser.find_element(By.XPATH,locator.notification_success_checkout)
    context.browser.implicitly_wait(10)
    context.browser.find_element(By.XPATH,locator.menunggu_pembayaran)