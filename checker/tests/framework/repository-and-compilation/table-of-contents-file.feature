Feature: The publication has a `toc.yml` with a `toc` key that holds a map of sections.

  Scenario: "toc.yml" has no "toc" key
    Given a valid Building Block Specification
    And the file "toc.yml" contains:
      """
      pages: []
      """
    When the publication is checked
    Then the requirement is not met
