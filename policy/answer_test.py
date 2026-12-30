from answer import FORM, read, reply

def form(**change):
    pick = {"use": "Betting offers", "answer": "Yes", "age": "34", "region": "Europe", "self_excluded": "Yes"} | change
    return "\r\n\r\n".join(f"### {q}\r\n\r\n{pick[key]}" for q, (key, _) in FORM.items())

assert reply(read(form())).startswith("## No betting offers") and "| Safety | **Stopped here** |" in reply(read(form()))
assert reply(read(form(use="Personalized ads", answer="They haven't answered"))).startswith("## General ads instead")
assert reply(read(form(use="Personalized ads", answer="They haven't answered", region="US"))).startswith("## Personalized ads")
assert reply(read(form(use="AI training", age="16"))).startswith("## Left out of AI training")
for bad in ("", "hello", form(age="$(id)"), form(use="@someone <script>"), form(region="_No response_")): assert reply(read(bad)).startswith("I couldn't read that")
print("replies: ok")
