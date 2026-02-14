Feature: Buy voucher
    Scenario: Buy voucher
        Given User in login page
        When User clicks button masuk
        And User enters valid email 
        And User clicks button masuk akun
        And User enters valid password
        And User clicks button masuk akun
        Then User success login and notification success appears
            When User clicks voucher roblox
            And User clicks gift roblox 50000
            And User clicks qris
            When User clicks Buy
            Then Success buy voucher and success notification appears

