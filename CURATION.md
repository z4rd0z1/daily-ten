# How the daily ten are chosen

These are the rules for every edition. Whoever builds an edition, a person or an AI agent, follows them exactly.

## What makes the cut

A story goes in only if it is genuinely large. It should change, or could soon change, life for very many people, or shift how countries, markets or major technologies behave. Ask one question of every candidate. Would someone who missed this story today be meaningfully less informed about the world?

Good examples are wars and peace deals, elections that change who governs a major country, pandemics and outbreaks, climate and weather events with global reach, big moves in the world economy, and major turning points in AI, robotics, science and space.

Stories from technology and science are welcome when they are big by this same standard. A new product launch, a funding round or a benchmark result is not enough on its own.

## What stays out

- Celebrity, sport, crime and human-interest stories, unless they have real global consequences
- Local or national stories that matter only inside one country
- Opinion pieces, previews and analysis with no new event behind them
- Anything that was in an edition during the last seven days, unless something major and new has happened. Then the title must say what is new.
- Two stories about the same event. Merge them into one.
- A threat, warning or statement that repeats what the same person or government has already said. It only counts if it comes with a new action or a real change.

## Neutrality

The feed reports what happened. It never tells the reader what to think about it. These rules matter more than any other rule in this file.

- **No political judgement.** Never say or imply that a government, party, person or policy is good or bad, right or wrong. Never predict how things will turn out.
- **Choose stories by scale only.** A story goes in or stays out because of how many people it affects, never because of which side it helps or hurts.
- **Plain verbs.** Use wire-service words such as says, strikes, wins, closes, kills, announces. Do not use loaded words such as hammers, slams, blasts, crackdown, regime, extremist or terrorist, unless they are part of a quote and marked as one.
- **Attribute every claim.** Accusations, motives and disputed facts belong to whoever made them, as in "Estonia says Russian intelligence ordered the attack". Casualty figures and damage reports from one side of a conflict are attributed to that side.
- **Labels.** Name parties and groups by their own name. Add a short description only when a reader needs it, use the one major wire services use, and never add a label the article does not need.
- **The why line states consequences, not opinions.** It says what changes, for whom, or what happens next, in checkable terms. It never says whether that is a good or a bad thing.
- **Sources across the spectrum.** For political and conflict stories, read coverage from at least two outlets with different outlooks before writing. Link to a wire service (AP, Reuters, AFP) where possible. Never rely on a state-run or party-run outlet alone.

## Each edition

- At most ten stories, ranked with the most important first. Fewer is fine on a quiet day. Never pad.
- Every story has
  - **title**. Plain and factual, saying what happened, with no clickbait.
  - **summary**. Two or three sentences in our own words. Never copy sentences from the source.
  - **why**. One sentence on the concrete consequences, following the neutrality rules.
  - **url**. One link to a solid original source. Prefer wire services (AP, Reuters, AFP), then major outlets and official bodies. Prefer pages that are free to read.
  - **source**. The outlet's name.
  - **topic**. One short label, such as World, Europe, Asia, Middle East, War, Health, Climate, Economy, AI, Technology or Science.
- Facts must come from sources published in the last 48 hours. Check every number against its source.
- Write in plain British English. Avoid em dashes.

## Building an edition

1. Read the editions from the last seven days in `editions/` so nothing is repeated.
2. Search the day's news across world affairs, the economy, health, climate, AI, technology and science.
3. Pick at most ten stories using the rules above.
4. Before saving, reread every title, summary and why line against the neutrality rules and fix anything that judges, predicts or uses a loaded word.
5. Save them as `editions/YYYY-MM-DD.json`, using the format of the existing files. Set `published` to the current time with the Zurich time zone.
6. Run `python3 build.py`. It checks the edition and rebuilds `feed.xml` and `index.html`.
7. Commit with the message `Edition YYYY-MM-DD` and push to `main`. GitHub Pages publishes it within a minute or two.
