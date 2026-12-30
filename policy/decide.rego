# May this use of a person's data go ahead?
# Protections come first, so a yes can never outrank them. Then the person's answer, then the rule for their region.
# Same rules as the policy example on https://custodia-admin.github.io/Portfolio/. The app and its policy are invented.
package decide

import rego.v1

outcomes := {
	"personalized_ads": {"allowed": "Personalized ads", "stopped": "General ads instead"},
	"betting_offers": {"allowed": "Betting offers", "stopped": "No betting offers"},
	"ai_training": {"allowed": "Used for AI training", "stopped": "Left out of AI training"},
}

valid if {
	outcomes[input.use]
	input.answer in {"yes", "no", "unanswered"}
	input.region in {"US", "Europe"}
	is_number(input.age)
	is_boolean(input.self_excluded)
}

protection := "They are self-excluded from gambling, and that outranks any answer." if {
	input.use == "betting_offers"
	input.self_excluded
} else := "They are under 18, and that outranks any answer." if input.age < 18

region_allows if {
	input.use == "personalized_ads"
	input.region == "US"
}

default result := {"allowed": false, "stopped_by": "request", "outcome": "Nothing happens", "reason": "The request was incomplete."}

result := {"allowed": false, "stopped_by": "protections", "outcome": outcomes[input.use].stopped, "reason": protection} if {
	valid
	protection
} else := {"allowed": false, "stopped_by": "answer", "outcome": outcomes[input.use].stopped, "reason": "They said no."} if {
	valid
	input.answer == "no"
} else := {"allowed": true, "stopped_by": "", "outcome": outcomes[input.use].allowed, "reason": "They said yes, and nothing overrules it."} if {
	valid
	input.answer == "yes"
} else := {"allowed": true, "stopped_by": "", "outcome": outcomes[input.use].allowed, "reason": "They haven't answered. In the US, this app's policy allows it until they say no."} if {
	valid
	region_allows
} else := {"allowed": false, "stopped_by": "region", "outcome": outcomes[input.use].stopped, "reason": "They haven't answered, and this app's policy treats that as a no here."} if {
	valid
}
