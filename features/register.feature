Feature: Register
    Scenario: Register using valid data
        Given User in register page
        When User clicks button daftar sekarang
        And User enters nama depan
        And User enters nama belakang
        And User enters nomor whatsapp
        And User enters email for register
        And User enters password
        And User confirms password 
        And User checks setuju
        And User clicks button buat akun
        And User clicks kirim otp via email
        When User clicks button lanjutkan
        Then User success register
