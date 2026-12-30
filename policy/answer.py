"""Reads the issue form, asks Open Policy Agent, prints the reply. Only the listed options are accepted, so nothing a visitor types is repeated or run."""
import json, os, re, subprocess

FORM = {
    "What do you want to use their data for?": ("use", {"Personalized ads": "personalized_ads", "Betting offers": "betting_offers", "AI training": "ai_training"}),
    "What did they answer?": ("answer", {"Yes": "yes", "No": "no", "They haven't answered": "unanswered"}),
    "How old are they?": ("age", {a: int(a) for a in ("16", "17", "18", "34", "52")}),
    "Where do they live?": ("region", {"Europe": "Europe", "US": "US"}),
    "Have they excluded themselves from gambling?": ("self_excluded", {"No": False, "Yes": True}),
}
HERE = os.path.dirname(os.path.abspath(__file__))

def read(body):
    got = {q.strip(): a.strip() for q, a in re.findall(r"^### (.+?)\s*\n+(.+?)\s*$", body.replace("\r", ""), re.M)}
    try: return {key: options[got[q]] for q, (key, options) in FORM.items()}
    except KeyError: return None

def decide(person):
    out = subprocess.run(["opa", "eval", "-d", f"{HERE}/decide.rego", "-I", "-f", "json", "data.decide.result"], input=json.dumps(person), capture_output=True, text=True, check=True).stdout
    return json.loads(out)["result"][0]["expressions"][0]["value"]

def reply(person):
    if person is None: return "I couldn't read that. Please use the form and pick one option for each question."
    r = decide(person); order = ["protections", "answer", "region"]; stop = order.index(r["stopped_by"]) if r["stopped_by"] in order else None
    rows = []
    for i, (key, name) in enumerate(zip(order, ("Safety", "Answer", "Region"))):
        if stop is not None and i > stop: state = "Not reached"
        elif i == stop: state = "**Stopped here**"
        elif key == "region" and person["answer"] == "yes": state = "Not needed"
        elif key == "answer" and person["answer"] == "unanswered": state = "No answer, so the region decides"
        else: state = "Passed"
        rows.append(f"| {name} | {state} |")
    return "\n".join([f"## {r['outcome']}", "", r["reason"], "", "| Check | Result |", "| --- | --- |", *rows, "", "<details><summary>What the policy was given, and what it returned</summary>", "",
                      "```json", json.dumps({"input": person, "result": r}, indent=2), "```", "", "</details>", "",
                      "Decided by [this policy](https://github.com/Custodia-Admin/Custodia-Admin/blob/main/policy/decide.rego). Change one thing and [ask again](https://github.com/Custodia-Admin/Custodia-Admin/issues/new?template=ask.yml)."])

if __name__ == "__main__": print(reply(read(os.environ.get("ISSUE_BODY", ""))))
