import os
from behave import *
from selenium.webdriver.common.by import By
from locators import locator
from time import sleep

@given(u'User in forget password page')
def step_impl(context):
    context.browser.implicitly_wait(10)
    context.browser.find_element(By.XPATH,locator.button_close_lucide).click()
    context.browser.implicitly_wait(10)
    context.browser.find_element(By.XPATH,locator.button_masuk).click()
    sleep(5)

@when(u'User clicks lupa password')
def step_impl(context):
    context.browser.implicitly_wait(10)
    context.browser.find_element(By.XPATH,locator.button_lupa_password).click()
    sleep(5)

@when(u'User enters valid email to reset')
def step_impl(context):
    context.browser.implicitly_wait(10)
    context.browser.find_element(By.XPATH,locator.input_email_identifier).send_keys("tamanyanghijau@gmail.com")
    sleep(5)

@when(u'User clicks kirim kode otp button')
def step_impl(context):
    context.browser.implicitly_wait(10)
    context.browser.find_element(By.XPATH,locator.button_kirim_kode_otp).click()
    sleep(5)

@then(u'User success reset password and check otp in email')
def step_impl(context):
    pass
