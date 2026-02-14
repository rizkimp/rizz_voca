import os
from behave import *
from selenium.webdriver.common.by import By
from locators import locator
from time import sleep

@given(u'User in login page')
def step_impl(context):
    context.browser.implicitly_wait(10)
    context.browser.find_element(By.XPATH,locator.button_close_lucide).click()
    context.browser.implicitly_wait(10)
    context.browser.find_element(By.XPATH,locator.button_masuk)

@when(u'User clicks button masuk')
def step_impl(context):
    context.browser.implicitly_wait(10)
    context.browser.find_element(By.XPATH,locator.button_masuk).click()

@when(u'User enters valid email')
def step_impl(context):
    context.browser.implicitly_wait(10)
    context.browser.find_element(By.XPATH,locator.input_email).send_keys("tamanyanghijau@gmail.com")

@when(u'User clicks button masuk akun')
def step_impl(context):
    context.browser.implicitly_wait(10)
    context.browser.find_element(By.XPATH,locator.button_masuk_akun).click()

@when(u'User enters valid password')
def step_impl(context):
    context.browser.implicitly_wait(10)
    context.browser.find_element(By.XPATH,locator.input_password).send_keys("Sh4l2525!")

@then(u'User success login and notification success appears')
def step_impl(context):
    context.browser.implicitly_wait(10)
    context.browser.find_element(By.XPATH,locator.notification_success_login)
    context.browser.implicitly_wait(10)
    context.browser.find_element(By.XPATH,locator.button_avatar)