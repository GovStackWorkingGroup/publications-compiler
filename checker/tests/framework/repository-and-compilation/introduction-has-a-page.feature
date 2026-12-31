Feature: The publication lists at least one page under `introduction`.

  Scenario: The introduction is empty
    Given a valid guide
    And the file "toc.yml" contains:
      """
      toc:
        introduction: []
        chapters: [first_chapter.md, last_chapter.md]
        resources: [api/, guide.md]
      """
    When the publication is checked
    Then the requirement is not met
