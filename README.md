# The Snug

A pub quiz you answer by typing. There are more than 5,000 cards, ranked from 1 (opening) to 10 (wipeout), across geography, history, science, nature, literature, film and television, music, art, sport, food and drink, language, mythology, technology, mathematics, and general knowledge.

On the start page you pick the subjects, how many questions (up to 50), and a difficulty range. A round will not ask the same fact twice when it can avoid it. If the mix you chose has fewer cards than you asked for, the round uses what is there.

Answers are typed. The marker ignores case, accents, and punctuation, accepts British and American spelling, allows a small typo on longer answers, and takes a surname when the person is unambiguous. A question can list several fair answers (a capital and its former name, either founder, any neighbour). Years and short codes are marked strictly, so Elizabeth I is not Elizabeth II and Iran is not Iraq. An answer that is off by one year or one number is called close and does not score.

## Run it

```bash
npm install
npm run dev
```

Then open http://127.0.0.1:4721.

```bash
npm test
npm run lint
```

## The cards

The bank lives in `src/data/questions.json`. Regenerate it with:

```bash
npm run questions
```

That script reads `scripts/source/countries.json` plus the tables in `scripts/extras.py`, `scripts/more_culture.py`, and `scripts/more_facts.py`. It will not write the file unless it can produce at least 5,000 questions.
