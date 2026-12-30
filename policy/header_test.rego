package header_test

import rego.v1

import data.header

base := {"purpose": "marketing", "agreed_to": ["marketing", "personalization", "analytics", "ai_training"], "age": 16, "region": "US", "interests": ["football"]}

ask(change) := r if r := header.result with input as object.union(base, change)

test_marketing_us_at_16 if ask({}) == {"stopped_at": "", "branch": "marketing_us"}

test_marketing_us_at_15 if ask({"age": 15}).stopped_at == "policy"

test_marketing_europe_needs_18 if {
	ask({"region": "Europe", "age": 17}).stopped_at == "policy"
	ask({"region": "Europe", "age": 18}).stopped_at == ""
}

test_no_yes_stops_first if ask({"agreed_to": []}).stopped_at == "choice"

test_interest_decides_personalization if {
	ask({"purpose": "personalization"}) == {"stopped_at": "", "branch": "football"}
	ask({"purpose": "personalization", "interests": ["tennis"]}) == {"stopped_at": "", "branch": "tennis"}
	ask({"purpose": "personalization", "interests": ["cycling"]}).stopped_at == "policy"
}

test_ai_training_is_switched_off if ask({"purpose": "ai_training", "age": 40}).stopped_at == "choice"

test_empty_request_is_stopped if header.result.stopped_at == "choice" with input as {}
