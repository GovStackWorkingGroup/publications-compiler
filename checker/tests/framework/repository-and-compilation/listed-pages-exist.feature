Feature: The publication lists only files and folders that exist.

  Scenario Outline: A listed file or folder does not exist
    Given a valid Building Block Specification
    And "- <entry>" is listed after "- guide.md" in "toc.yml"
    When the publication is checked
    Then the requirement is not met

    Examples:
      | entry         |
      | no_page.md    |
      | no_folder/    |
