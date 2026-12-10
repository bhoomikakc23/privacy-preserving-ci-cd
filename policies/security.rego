package cicd.security

import rego.v1

default allow := false

allow if {
    input.gitleaks_passed == true
    input.trufflehog_passed == true
    input.vault_access == true
}