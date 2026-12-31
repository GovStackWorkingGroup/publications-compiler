Feature: The publication lists every file of its `introduction/`, its body and `resources/`, one by one or by folder.

  Scenario: A file is not listed
    Given a valid Building Block Specification
    And the file "resources/extra.md" is added
    When the publication is checked
    Then the requirement is not met

  Scenario: The folder of a file is listed
    Given a valid Building Block Specification
    And the file "resources/api/second.json" is added
    When the publication is checked
    Then the requirement is met
