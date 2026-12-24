"""Short mathematical judgements within authored teaching sequences.

Role: generate · Part of: questionbank/ladders · Pure

Keep the original calculation, mathematical model and answer.
A pupil's proposed answer adds a decision and an explanation.
The private claim record supports independent verification and
future interactive presentation.
"""


def judgement(question, wrong, explanation, rng, reference=False,
              name="Sam"):
    """Keep the authored verdict for Set A and vary it for fresh sets."""
    correct = reference if rng is None else rng.choice((True, False))
    proposed = question["result"] if correct else str(wrong)
    return attach(question, proposed, correct, explanation, name)
def attach(question, claim, correct, explanation, name="Sam"):
    """Ask the student to assess a proposed mathematical answer."""
    claim = str(claim)
    answer = str(question["result"])

    if type(correct) is not bool:
        raise TypeError("A claim needs a Boolean verdict")
    if not explanation.strip():
        raise ValueError("A claim needs an explanation")
    if not correct and claim == answer:
        raise ValueError("An incorrect claim matches the answer")

    if "prompt" in question:
        original = list(question["prompt"])
    elif "display" in question:
        original = [question["display"]]
    else:
        original = [question["expression"]]

    question["prompt"] = original + [
        "%s's answer is" % name,
        claim,
        "Is %s right? Explain and correct any mistake." % name,
    ]

    verdict = "Yes. " if correct else "No. "
    reason = verdict + explanation

    question["claim_check"] = {
        "claim": claim,
        "correct": correct,
        "explanation": explanation,
        "name": name,
    }
    question["solution"] = [answer, reason]

    question["teaching_steps"] = list(
        question.get("teaching_steps", [])
    ) + [{"kind": "text", "value": reason}]
    return question