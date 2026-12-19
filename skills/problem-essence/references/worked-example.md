# Worked example: "Why does equity have value?"

A full pass, to show the expected depth. Real answers should be shorter when the question is smaller.

## 1. Restate

The question bundles several:
- Which equity? Public stock, private startup shares, employee options?
- Value or price? Price is what the market pays now; value is what it should be worth.
- Valuable to whom?

Sharpened: **Why would anyone hand over cash for a certificate of ownership?** This drops the default assumption that "stocks are obviously worth something."

## 2. Classify

Half complicated (corporate finance explains the mechanism well), half complex (prices carry collective belief and reflexivity that can't be derived). Reasoning settles the first half; only observation settles the second.

## 3. Dig

- Why buy a share? → You expect to get more back.
- Get what back? → Dividends, buybacks, acquisition proceeds, liquidation residue, or a sale to the next buyer.
- Why would the next buyer pay? → Same expectation. **Circularity risk**: if the only reason is "someone will buy it later," it's a greater-fool loop.
- What breaks the loop? → Someone must eventually be able to **actually collect cash or control**.
- Why can they? → **Law enforces the residual claim**: employees, suppliers and creditors are paid first, and what remains belongs to shareholders.

That's the foundation.

## 4. Decompose (sources of value, MECE)

1. **Cash-flow claim**: dividends, buybacks, acquisition consideration, liquidation residue. The fundamental anchor.
2. **Control**: votes, board seats, deciding whether to sell the company. Source of control premiums.
3. **Liquidity**: the ability to exit. Why private shares trade at a discount.
4. **Optionality**: limited liability caps the downside at your investment while the upside is open. Merton's model treats equity as a call option on the firm's assets, which is why near-bankrupt stocks still have a price.
5. **Belief and narrative**: short-term prices can diverge from fundamentals and even change them (a high share price lowers the cost of raising capital). Soros called this reflexivity.

Hypothesis: the essence is (1) plus the legal enforcement behind it.

## 5. Strip assumptions

- **Edge case: a company that never pays dividends.** Does its stock have value? Yes (early Amazon, Berkshire). The cash stays inside the company and the claim on it remains, collectable later through buybacks, acquisition or future dividends.
- **Inversion: what makes equity worthless?**
  - Law stops protecting the claim (e.g., shares held by foreign investors cut off from a market by sanctions, or holding structures whose enforceability is doubtful).
  - The company will never return cash and can never be acquired.
  - Unlimited dilution, or governance fully captured by insiders.

All three attack the same thing: **an enforceable claim**.

## 6. Test

- **Removal**: remove legal enforceability and dividends, control and liquidation rights collapse together; only belief remains. Pass.
- **Explanatory power**: explains private-company discounts, discounts on legally fragile structures, controversy over dual-class shares, and why tokens without cash-flow rights are hard to value. Pass.
- **Actionability**: for any asset, ask: what do I have a claim on, who enforces it, how does cash flow back to me? Pass.

## Output

**Essence**: equity is a legally enforced claim on a business's residual cash flows and decisions, plus the optionality that limited liability gives. Market price = the discounted value of that claim + collective belief; liquidity decides whether you can realize it.

**Open edge**: can an asset with no enforceable cash-flow claim hold value long-term on belief and network effects alone? Gold, bitcoin and many tokens are live cases. This is exactly where the complicated part ends and the complex part begins.
