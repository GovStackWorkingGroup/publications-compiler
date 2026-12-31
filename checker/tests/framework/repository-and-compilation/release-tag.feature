Feature: The publication is released with a tag that names a version in `metadata.yml`.

  Scenario: No version has the number in the tag
    Given a valid Building Block Specification
    When the publication is released with the tag "v9.9.9"
    Then the requirement is not met

  Scenario: The tag names the latest version
    Given a valid Building Block Specification
    When the publication is released with the tag "v1.1.0"
    Then the requirement is met
