Feature: The publication names every file listed in `toc.yml` in `snake_case`, except functionality files.

  Scenario: A listed page is not in snake_case
    Given a valid Building Block Specification
    And the file "introduction/Second-Page.md" is added
    And "- Second-Page.md" is listed after "- overview.md" in "toc.yml"
    When the publication is checked
    Then the requirement is not met

  Scenario: A functionality file is in kebab-case
    Given a valid Building Block Specification
    And the file "modules/core/functionalities/functionality-b.md" is added
    And "- functionalities/functionality-b.md" is listed after "- functionalities/functionality-a.md" in "toc.yml"
    When the publication is checked
    Then the requirement is met

  Scenario: A file that is not listed by name has any name
    Given a valid Building Block Specification
    And the file "resources/api/Second API.json" is added
    When the publication is checked
    Then the requirement is met
