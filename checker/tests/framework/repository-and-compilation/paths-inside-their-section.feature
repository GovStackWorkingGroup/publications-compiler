Feature: The publication lists only paths inside the folder of their section.

  Scenario: A path leaves the folder of its section
    Given a valid Building Block Specification
    And "- ../README.md" is listed after "- guide.md" in "toc.yml"
    When the publication is checked
    Then the requirement is not met
