Feature: The publication lists as pages only Markdown files, folders, and `terminology.yml` and `references.yml` under `introduction`.

  Scenario Outline: A listed file is not a page
    Given a valid Building Block Specification
    And the file "resources/<file>" is added
    And "- <file>" is listed after "- guide.md" in "toc.yml"
    When the publication is checked
    Then the requirement is not met

    Examples:
      | file      |
      | data.yml  |
      | data.csv  |

  Scenario: "terminology.yml" and "references.yml" are pages of the introduction
    Given a valid Building Block Specification
    When the publication is checked
    Then the requirement is met
