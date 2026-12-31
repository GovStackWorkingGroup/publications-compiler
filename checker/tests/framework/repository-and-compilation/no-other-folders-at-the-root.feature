Feature: The publication keeps no folder at the root of its repository that is not in the repository layout.

  Scenario: A folder is not in the repository layout
    Given a valid Building Block Specification
    And the file "drafts/page.md" is added
    When the publication is checked
    Then the requirement is not met

  Scenario: The name of a folder starts with a full stop
    Given a valid Building Block Specification
    And the file ".vscode/settings.json" is added
    When the publication is checked
    Then the requirement is met
