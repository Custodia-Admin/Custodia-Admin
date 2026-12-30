# The rules behind the header. First a person has to say yes to the purpose. Then the policy checks region, age or interests.
# The sports app, its people and its policy are invented.
package header

import rego.v1

# Purposes the company has switched on.
enabled := {"marketing", "personalization", "analytics"}

agreed if {
	input.purpose in enabled
	input.purpose in input.agreed_to
}

# Each purpose splits into its own rules.
branch := "marketing_us" if {
	input.purpose == "marketing"
	input.region == "US"
} else := "marketing_europe" if {
	input.purpose == "marketing"
	input.region == "Europe"
} else := "football" if {
	input.purpose == "personalization"
	not "tennis" in input.interests
} else := "tennis" if {
	input.purpose == "personalization"
} else := "analytics" if {
	input.purpose == "analytics"
}

rule_met if {
	branch == "marketing_us"
	input.age >= 16
}

rule_met if {
	branch == "marketing_europe"
	input.age >= 18
}

rule_met if {
	branch in {"football", "tennis"}
	branch in input.interests
}

rule_met if {
	branch == "analytics"
	input.age >= 16
}

default stopped_at := "choice"

stopped_at := "policy" if {
	agreed
	not rule_met
}

stopped_at := "" if {
	agreed
	rule_met
}

default result := {"stopped_at": "choice", "branch": ""}

result := {"stopped_at": stopped_at, "branch": branch}
