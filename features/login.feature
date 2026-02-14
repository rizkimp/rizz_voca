Feature: Login
  Scenario: Success login with valid credentials
    Given User in login page
    When User clicks button masuk
    And User enters valid email 
    And User clicks button masuk akun
    And User enters valid password
    And User clicks button masuk akun
    Then User success login and notification success appears