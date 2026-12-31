Feature: The publication names the Editorial Committee as the owner of `metadata.yml` in `.github/CODEOWNERS`.

  Scenario: There is no "CODEOWNERS" file
    Given a valid Building Block Specification
    And the file ".github/CODEOWNERS" is removed
    When the publication is checked
    Then the requirement is not met

  Scenario: Another team owns "metadata.yml"
    Given a valid Building Block Specification
    And the file ".github/CODEOWNERS" contains:
      """
      /metadata.yml @GovStackWorkingGroup/example-team
      """
    When the publication is checked
    Then the requirement is not met
