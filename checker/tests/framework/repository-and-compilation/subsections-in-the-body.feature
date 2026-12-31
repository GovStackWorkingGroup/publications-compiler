Feature: The publication groups pages into subsections only in its body, one level deep.

  Scenario: The resources have a subsection
    Given a valid guide
    And "- More: [page.md]" is listed after "- guide.md" in "toc.yml"
    When the publication is checked
    Then the requirement is not met

  Scenario: A subsection has a subsection
    Given a valid guide
    And the file "toc.yml" contains:
      """
      toc:
        introduction: [overview.md, terminology.yml, references.yml]
        chapters:
          - First steps:
              - Before you start:
                  - first_chapter.md
          - last_chapter.md
        resources: [api/, guide.md]
      """
    When the publication is checked
    Then the requirement is not met

  Scenario: A chapter is in a subsection
    Given a valid guide
    When the publication is checked
    Then the requirement is met
