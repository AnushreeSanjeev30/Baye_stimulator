"""
Kahneman & Tversky's "Librarian vs. Farmer" problem (base-rate neglect)
========================================================================

THE ORIGINAL EXPERIMENT
------------------------
Participants read a personality sketch like:

    "Steve is very shy and withdrawn, invariably helpful but with
    little interest in people or in the world of reality. A meek and
    tidy soul, he has a need for order and structure, and a passion
    for detail."

They were then asked: is Steve more likely a LIBRARIAN or a FARMER?

Most people say "librarian" -- the description matches the librarian
STEREOTYPE closely (this is the "representativeness heuristic"). But
they ignore the BASE RATE: in the real population, farmers outnumber
male librarians by roughly 20 to 1. Even if the description fits a
librarian better than a farmer, there are so many more farmers that,
statistically, Steve is still more likely to be a farmer.

This script computes the correct answer with Bayes' theorem and
compares it against the "intuitive" (base-rate-ignoring) answer.

BAYES' THEOREM
---------------
    P(H | E) = P(E | H) * P(H) / P(E)

Where, for our problem:
    H  = hypothesis "Steve is a librarian" (vs. "Steve is a farmer")
    E  = evidence "personality sketch fits Steve"
    P(H)      = base rate (prior) of librarians vs farmers in the population
    P(E | H)  = likelihood: how well the sketch fits a typical librarian
    P(E | ~H) = likelihood: how well the sketch fits a typical farmer
    P(E)      = P(E|H)*P(H) + P(E|~H)*P(~H)   (total probability)

INPUTS  (edit the numbers in `main()` below)
----------------------------------------------
- base_rate_librarian : fraction of the relevant population who are librarians
- base_rate_farmer     : fraction who are farmers
- p_evidence_given_librarian : P(sketch fits | person is a librarian)
- p_evidence_given_farmer    : P(sketch fits | person is a farmer)

OUTPUT
-------
- Printed posterior probabilities P(librarian | sketch) and P(farmer | sketch)
- A bar chart comparing:
    1) the base rates alone (prior, ignoring the sketch)
    2) the "intuitive" answer people give (uses only representativeness,
       ignores base rate entirely -- i.e. treats P(H)=P(~H))
    3) the correct Bayesian posterior (uses both base rate + evidence)
"""

import matplotlib.pyplot as plt


def bayes_posterior(prior_h, prior_not_h, like_h, like_not_h):
    """
    Compute P(H | E) and P(~H | E) via Bayes' theorem.

    prior_h, prior_not_h : P(H), P(~H)          -- base rates
    like_h, like_not_h   : P(E|H), P(E|~H)       -- how well evidence fits each
    """
    numerator_h = like_h * prior_h
    numerator_not_h = like_not_h * prior_not_h
    total_evidence = numerator_h + numerator_not_h  # P(E), total probability

    posterior_h = numerator_h / total_evidence
    posterior_not_h = numerator_not_h / total_evidence
    return posterior_h, posterior_not_h


def representativeness_only(like_h, like_not_h):
    """
    Simulates the *intuitive* human judgment: people largely judge by how
    well the description "represents" the stereotype and effectively ignore
    the base rate (i.e. behave as if prior_h == prior_not_h == 0.5).
    """
    return bayes_posterior(0.5, 0.5, like_h, like_not_h)


def main():
    # ---------------- INPUTS ----------------
    # Real-world-ish base rates (illustrative, e.g. US labor force):
    base_rate_librarian = 0.0004   # ~0.04% of workforce
    base_rate_farmer = 0.02        # ~2% of workforce
    # Renormalize so the two hypotheses sum to 1 (we're only comparing
    # these two occupations, treating "librarian vs farmer" as the full space)
    total = base_rate_librarian + base_rate_farmer
    prior_librarian = base_rate_librarian / total
    prior_farmer = base_rate_farmer / total

    # Likelihoods: how well the "shy, tidy, detail-oriented" sketch fits
    # a typical person in each occupation (subjective, elicited from raters)
    p_evidence_given_librarian = 0.60   # sketch fits librarians well
    p_evidence_given_farmer = 0.05      # sketch fits farmers poorly

    # ---------------- COMPUTE ----------------
    post_librarian, post_farmer = bayes_posterior(
        prior_librarian, prior_farmer,
        p_evidence_given_librarian, p_evidence_given_farmer,
    )

    intuitive_librarian, intuitive_farmer = representativeness_only(
        p_evidence_given_librarian, p_evidence_given_farmer
    )

    # ---------------- OUTPUT ----------------
    print("=" * 60)
    print("BASE RATES (prior, before seeing the sketch)")
    print(f"  P(librarian) = {prior_librarian:.4f}")
    print(f"  P(farmer)    = {prior_farmer:.4f}")
    print()
    print("LIKELIHOODS (how well the sketch fits each occupation)")
    print(f"  P(sketch | librarian) = {p_evidence_given_librarian:.2f}")
    print(f"  P(sketch | farmer)    = {p_evidence_given_farmer:.2f}")
    print("=" * 60)
    print("INTUITIVE answer (representativeness heuristic, ignores base rate)")
    print(f"  P(librarian | sketch) ~= {intuitive_librarian:.3f}")
    print(f"  P(farmer    | sketch) ~= {intuitive_farmer:.3f}")
    print(f"  --> Most people guess: "
          f"{'LIBRARIAN' if intuitive_librarian > intuitive_farmer else 'FARMER'}")
    print("=" * 60)
    print("CORRECT Bayesian posterior (uses base rate + sketch)")
    print(f"  P(librarian | sketch) = {post_librarian:.3f}")
    print(f"  P(farmer    | sketch) = {post_farmer:.3f}")
    print(f"  --> Statistically correct answer: "
          f"{'LIBRARIAN' if post_librarian > post_farmer else 'FARMER'}")
    print("=" * 60)

    # ---------------- VISUALIZE ----------------
    labels = ["Base rate only\n(prior)", "Intuitive guess\n(ignores base rate)",
              "Bayesian posterior\n(correct)"]
    librarian_vals = [prior_librarian, intuitive_librarian, post_librarian]
    farmer_vals = [prior_farmer, intuitive_farmer, post_farmer]

    x = range(len(labels))
    width = 0.35

    fig, ax = plt.subplots(figsize=(8, 5.5))
    bars1 = ax.bar([i - width / 2 for i in x], librarian_vals, width,
                    label="Librarian", color="#4C9A8C")
    bars2 = ax.bar([i + width / 2 for i in x], farmer_vals, width,
                    label="Farmer", color="#C1533F")

    for bars in (bars1, bars2):
        for b in bars:
            h = b.get_height()
            ax.annotate(f"{h:.2f}", xy=(b.get_x() + b.get_width() / 2, h),
                        xytext=(0, 3), textcoords="offset points",
                        ha="center", fontsize=9)

    ax.set_xticks(list(x))
    ax.set_xticklabels(labels)
    ax.set_ylabel("Probability")
    ax.set_title("Steve the shy, tidy person: Librarian vs. Farmer\n"
                  "(Kahneman & Tversky base-rate neglect demo)")
    ax.legend()
    ax.set_ylim(0, 1.0)
    fig.tight_layout()
    fig.savefig("/home/claude/librarian_farmer_bayes.png", dpi=150)
    print("Saved chart to librarian_farmer_bayes.png")


if __name__ == "__main__":
    main()
