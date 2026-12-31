Feature: The publication keeps no file at the root of its repository that is not in the repository layout.

  Scenario: A file is not in the repository layout
    Given a valid Building Block Specification
    And the file "notes.txt" is added
    When the publication is checked
    Then the requirement is not met
