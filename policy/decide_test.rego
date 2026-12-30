package decide_test

import rego.v1

import data.decide

base := {"use": "personalized_ads", "answer": "yes", "age": 34, "region": "Europe", "self_excluded": false}

ask(change) := r if r := decide.result with input as object.union(base, change)

test_yes if ask({}).allowed

test_no if ask({"answer": "no"}).stopped_by == "answer"

test_us_no_answer_allows_ads if ask({"answer": "unanswered", "region": "US"}).allowed

test_europe_no_answer_gets_general_ads if ask({"answer": "unanswered"}).outcome == "General ads instead"

test_us_no_answer_is_not_enough_for_training if not ask({"use": "ai_training", "answer": "unanswered", "region": "US"}).allowed

test_self_excluded_beats_yes if ask({"use": "betting_offers", "self_excluded": true}).stopped_by == "protections"

test_under_18_beats_yes if every use in ["personalized_ads", "betting_offers", "ai_training"] {
	ask({"use": use, "age": 17}).stopped_by == "protections"
}

test_18_is_allowed if ask({"age": 18}).allowed

test_empty_request_is_refused if not decide.result.allowed with input as {}

test_bad_values_are_refused if every change in [{"use": "other"}, {"answer": "YES"}, {"region": ""}, {"age": "34"}, {"self_excluded": "no"}] {
	ask(change).stopped_by == "request"
}
