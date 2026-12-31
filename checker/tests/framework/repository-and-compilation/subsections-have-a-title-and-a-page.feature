Feature: The publication gives every subsection a title and at least one page.

  Scenario: A subsection has no page
    Given a valid guide
    And "- Later steps: []" is listed after "- last_chapter.md" in "toc.yml"
    When the publication is checked
    Then the requirement is not met
