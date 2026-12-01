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

## Each edition

- At most ten stories, ranked with the most important first. Fewer is fine on a quiet day. Never pad.
- Every story has
  - **title**. Plain and factual, saying what happened, with no clickbait.
  - **summary**. Two or three sentences in our own words. Never copy sentences from the source.
  - **why**. One sentence on why it matters to the world.
  - **url**. One link to a solid original source. Prefer wire services and major outlets (AP, Reuters, BBC, AFP, the Guardian, Al Jazeera, PBS, NBC, DW, Euronews) or official bodies. Prefer pages that are free to read.
  - **source**. The outlet's name.
  - **topic**. One short label, such as World, Europe, Asia, Middle East, War, Health, Climate, Economy, AI, Technology or Science.
- Facts must come from sources published in the last 48 hours. Check every number against its source.
- Write in plain British English. Avoid em dashes.

## Building an edition

1. Read the editions from the last seven days in `editions/` so nothing is repeated.
2. Search the day's news across world affairs, the economy, health, climate, AI, technology and science.
3. Pick at most ten stories using the rules above.
4. Save them as `editions/YYYY-MM-DD.json`, using the format of the existing files. Set `published` to the current time with the Zurich time zone.
5. Run `python3 build.py`. It checks the edition and rebuilds `feed.xml` and `index.html`.
6. Commit with the message `Edition YYYY-MM-DD` and push to `main`. GitHub Pages publishes it within a minute or two.
