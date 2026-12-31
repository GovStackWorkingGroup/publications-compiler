Feature: The publication is not obsolete in the GovStack Index when a version is released.

  Scenario: The publication is obsolete
    Given a valid Building Block Specification
    And the GovStack Index says that the publication is obsolete
    When the publication is released with the tag "v1.1.0"
    Then the requirement is not met
