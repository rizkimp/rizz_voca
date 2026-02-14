import os
import random
from behave import *
from selenium.webdriver.common.by import By
from locators import locator
from time import sleep

@given(u'User in register page')
def step_impl(context):
    context.browser.implicitly_wait(10)
    context.browser.find_element(By.XPATH,locator.button_close_lucide).click()
    context.browser.implicitly_wait(10)
    context.browser.find_element(By.XPATH,locator.button_masuk).click()

@when(u'User clicks button daftar sekarang')
def step_impl(context):
    context.browser.implicitly_wait(10)
    context.browser.find_element(By.XPATH,locator.button_register).click()

@when(u'User enters nama depan')
def step_impl(context):
    context.browser.implicitly_wait(10)
    context.browser.find_element(By.XPATH,locator.input_first_name).send_keys("werrr")

@when(u'User enters nama belakang')
def step_impl(context):
    context.browser.implicitly_wait(10)
    context.browser.find_element(By.XPATH,locator.input_last_name).send_keys("zzzz")

@when(u'User enters nomor whatsapp')
def step_impl(context):
    phone_number = "08" + str(random.randint(100000000, 999999999))
    context.browser.implicitly_wait(10)
    context.browser.find_element(By.XPATH,locator.input_phone_number).send_keys(phone_number)

@when(u'User enters email for register')
def step_impl(context):
    random_email = f"hannzzzl{random.randint(10000,99999)}@gmail.com"
    context.browser.implicitly_wait(10)
    context.browser.find_element(By.XPATH,locator.input_email_register).send_keys(random_email)

@when(u'User enters password')
def step_impl(context):
    context.browser.implicitly_wait(10)
    context.browser.find_element(By.XPATH,locator.input_password_register).send_keys("Qwerty1!")

@when(u'User confirms password')
def step_impl(context):
    context.browser.implicitly_wait(10)
    context.browser.find_element(By.XPATH,locator.input_confirm_password).send_keys("Qwerty1!")

@when(u'User checks setuju')
def step_impl(context):
    context.browser.implicitly_wait(10)
    context.browser.find_element(By.XPATH,locator.checkbox_agreement).click()

@when(u'User clicks button buat akun')
def step_impl(context):
    context.browser.implicitly_wait(10)
    context.browser.find_element(By.XPATH,locator.button_buat_akun).click()

@when(u'User clicks kirim otp via email')
def step_impl(context):
    context.browser.implicitly_wait(10)
    context.browser.find_element(By.XPATH,locator.button_kirim_otp_via_email).click()

@when(u'User clicks button lanjutkan')
def step_impl(context):
    context.browser.implicitly_wait(10)
    context.browser.find_element(By.XPATH,locator.button_lanjutkan).click()

@then(u'User success register')
def step_impl(context):
    context.browser.implicitly_wait(10)
    context.browser.find_element(By.XPATH,locator.notification_success_register)