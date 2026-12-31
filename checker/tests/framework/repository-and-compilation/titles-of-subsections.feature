Feature: The publication gives no two subsections of `chapters` the same title.

  Scenario: Two subsections have the same title
    Given a valid guide
    And the file "toc.yml" contains:
      """
      toc:
        introduction: [overview.md, terminology.yml, references.yml]
        chapters:
          - Steps: [first_chapter.md]
          - Steps: [last_chapter.md]
        resources: [api/, guide.md]
      """
    When the publication is checked
    Then the requirement is not met
