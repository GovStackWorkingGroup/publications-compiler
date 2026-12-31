Feature: The publication calls the GovStack compiler from `.github/workflows/compile.yml` on every pull request and on every published release.

  Scenario: There is no workflow
    Given a valid Building Block Specification
    And the file ".github/workflows/compile.yml" is removed
    When the publication is checked
    Then the requirement is not met

  Scenario: The workflow does not run on releases
    Given a valid Building Block Specification
    And the file ".github/workflows/compile.yml" contains:
      """
      name: Compile
      on: pull_request
      jobs:
        compile:
          uses: GovStackWorkingGroup/publications-compiler/.github/workflows/compile.yml@v1
      """
    When the publication is checked
    Then the requirement is not met
