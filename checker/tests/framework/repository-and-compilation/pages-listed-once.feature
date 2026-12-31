Feature: The publication lists every page once.

  Scenario Outline: A page is listed twice
    Given a valid Building Block Specification
    And "- <entry>" is listed after "- guide.md" in "toc.yml"
    When the publication is checked
    Then the requirement is not met

    Examples:
      | entry       |
      | guide.md    |
      | ./guide.md  |
