Feature: The publication has the folders `ADR/`, `assets/`, `introduction/` and `resources/`.

  Scenario Outline: A required folder is missing
    Given a valid Building Block Specification
    And the folder "<folder>" is removed
    When the publication is checked
    Then the requirement is not met

    Examples:
      | folder         |
      | ADR/           |
      | assets/        |
      | introduction/  |
      | resources/     |

  Scenario: A folder that holds only a ".keep" file is present
    Given a valid Building Block Specification
    And the file "ADR/.keep" is the only file in "ADR/"
    When the publication is checked
    Then the requirement is met
