# The Snug

A pub quiz you answer by typing. There are 534 hand-curated questions, ranked from 1 (opening) to 10 (wipeout), balanced across 16 subjects: geography, history, science, nature, literature, film and television, music, art, sports, food and drink, language, mythology, technology, mathematics, general knowledge, and maps.

On the start page you pick the subjects, how many questions (up to 50), and a difficulty range. A round spreads across subjects and avoids repeating question shapes or facts when it can. If the mix you chose has fewer cards than you asked for, the round uses what is there.

Answers are typed. The marker ignores case, accents, and punctuation, accepts British and American spelling, allows a small typo on longer answers, and takes a surname when the person is unambiguous. A question can list several fair answers. Count and year questions also accept spoken numbers (`eleven`, `two hundred and six`, `nineteen sixty nine`, `two thousand and one`). Years and short codes are still marked strictly for everything else, so Elizabeth I is not Elizabeth II and Iran is not Iraq. An answer that is off by one year or one number is called close and does not score. On any card you can switch to four authored answers instead; a correct pick scores half a point.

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

The bank lives in `src/data/questions.json`, built from the curated category files in `scripts/bank/`. Maps cards use public-domain [Natural Earth](https://www.naturalearthdata.com/) outlines rendered to SVG in `public/maps/`. Regenerate maps and validate the bank with:

```bash
npm run questions
```
