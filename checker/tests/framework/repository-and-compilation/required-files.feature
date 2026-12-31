Feature: The publication has `metadata.yml`, `authors.yml` and `toc.yml` at the root of its repository.

  Scenario Outline: A required file is missing
    Given a valid Building Block Specification
    And the file "<file>" is removed
    When the publication is checked
    Then the requirement is not met

    Examples:
      | file          |
      | metadata.yml  |
      | authors.yml   |
      | toc.yml       |
