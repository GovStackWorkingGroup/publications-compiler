Feature: The publication lists only the sections of its type, in their order.

  Scenario: A section does not exist in any publication
    Given a valid Building Block Specification
    And "annex: [page.md]" is listed after "toc:" in "toc.yml"
    When the publication is checked
    Then the requirement is not met

  Scenario: A specification lists chapters
    Given a valid Building Block Specification
    And the file "chapters/first_chapter.md" is added
    And "chapters: [first_chapter.md]" is listed after "toc:" in "toc.yml"
    When the publication is checked
    Then the requirement is not met

  Scenario: A guide lists chapters
    Given a valid guide
    When the publication is checked
    Then the requirement is met
