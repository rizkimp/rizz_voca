Feature: Forget password
    Scenario: Forget password
        Given User in forget password page
        When User clicks lupa password
        And User enters valid email to reset
        And User clicks kirim kode otp button
        And User clicks kirim otp via email
        Then User success reset password and check otp in email