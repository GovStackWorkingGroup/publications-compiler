Feature: The publication lists at least one page in its body.

  Scenario: The body is empty
    Given a valid guide
    And the file "toc.yml" contains:
      """
      toc:
        introduction: [overview.md, terminology.yml, references.yml]
        chapters: []
        resources: [api/, guide.md]
      """
    When the publication is checked
    Then the requirement is not met
