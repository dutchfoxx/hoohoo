import type { MatchResult, Question } from "./types";

const ARTICLES = new Set(["a", "an", "the"]);
const EXTRA_FILLERS = new Set([
  "city",
  "capital",
  "of",
  "and",
  "please",
  "answer",
  "its",
  "it",
]);
const NAME_SUFFIXES = new Set(["jr", "sr", "jnr", "snr", "ii", "iii", "iv", "esq"]);
const PARTICLES = new Set([
  "van",
  "von",
  "de",
  "da",
  "di",
  "del",
  "della",
  "du",
  "la",
  "le",
  "st",
  "bin",
  "ibn",
  "af",
  "av",
  "ter",
  "ten",
]);

const SPELLING: Record<string, string> = {
  colour: "color",
  colours: "colors",
  favourite: "favorite",
  favourites: "favorites",
  honour: "honor",
  honours: "honors",
  honourable: "honorable",
  labour: "labor",
  neighbour: "neighbor",
  neighbourhood: "neighborhood",
  theatre: "theater",
  theatres: "theaters",
  centre: "center",
  centres: "centers",
  metre: "meter",
  metres: "meters",
  kilometre: "kilometer",
  kilometres: "kilometers",
  defence: "defense",
  offence: "offense",
  licence: "license",
  practise: "practice",
  grey: "gray",
  jewellery: "jewelry",
  catalogue: "catalog",
  programme: "program",
  aluminium: "aluminum",
  caesium: "cesium",
  sulphur: "sulfur",
  organise: "organize",
  organised: "organized",
  organisation: "organization",
  recognise: "recognize",
  recognised: "recognized",
  realise: "realize",
  realised: "realized",
  analyse: "analyze",
  analysed: "analyzed",
  civilisation: "civilization",
  specialise: "specialize",
  specialised: "specialized",
};

const CHAR_FOLD: Record<string, string> = {
  ø: "o",
  Ø: "o",
  æ: "ae",
  Æ: "ae",
  œ: "oe",
  Œ: "oe",
  ł: "l",
  Ł: "l",
  đ: "d",
  Đ: "d",
  ð: "d",
  Ð: "d",
  þ: "th",
  Þ: "th",
  ß: "ss",
  ŋ: "n",
  Ŋ: "n",
  ı: "i",
  İ: "i",
  ħ: "h",
  Ħ: "h",
};

const ROMAN: Record<string, string> = {
  i: "1",
  ii: "2",
  iii: "3",
  iv: "4",
  v: "5",
  vi: "6",
  vii: "7",
  viii: "8",
  ix: "9",
  x: "10",
  xi: "11",
  xii: "12",
  xiii: "13",
  xiv: "14",
  xv: "15",
  xvi: "16",
  xvii: "17",
  xviii: "18",
  xix: "19",
  xx: "20",
};

const ORDINALS: Record<string, string> = {
  first: "1",
  second: "2",
  third: "3",
  fourth: "4",
  fifth: "5",
  sixth: "6",
  seventh: "7",
  eighth: "8",
  ninth: "9",
  tenth: "10",
  eleventh: "11",
  twelfth: "12",
};

const ONES: Record<string, number> = {
  zero: 0,
  one: 1,
  two: 2,
  three: 3,
  four: 4,
  five: 5,
  six: 6,
  seven: 7,
  eight: 8,
  nine: 9,
  ten: 10,
  eleven: 11,
  twelve: 12,
  thirteen: 13,
  fourteen: 14,
  fifteen: 15,
  sixteen: 16,
  seventeen: 17,
  eighteen: 18,
  nineteen: 19,
  a: 1,
  an: 1,
};

const TENS: Record<string, number> = {
  twenty: 20,
  thirty: 30,
  forty: 40,
  fifty: 50,
  sixty: 60,
  seventy: 70,
  eighty: 80,
  ninety: 90,
};

function foldChars(input: string): string {
  let out = "";
  for (const ch of input) {
    out += CHAR_FOLD[ch] ?? ch;
  }
  return out;
}

/** Lowercase, strip accents and punctuation, fold spelling, saints, and small roman numerals. */
export function normalize(input: string): string {
  let s = foldChars(input).toLowerCase().normalize("NFD").replace(/\p{M}/gu, "");
  s = s.replace(/['’]/g, "");
  s = s.replace(/&/g, " and ");
  s = s.replace(/[^a-z0-9]+/g, " ");
  s = s.replace(/\s+/g, " ").trim();
  if (!s) return "";

  s = s.replace(/\b(st|saint)\b/g, "saint");
  s = s.replace(/\b(mt|mount)\b/g, "mount");
  s = s.replace(/\b(ft|fort)\b/g, "fort");
  s = s.replace(/\bww\s*2\b|\bwwii\b|\bworld war two\b|\bsecond world war\b/g, "world war 2");
  s = s.replace(/\bww\s*1\b|\bwwi\b|\bworld war one\b|\bfirst world war\b/g, "world war 1");

  const tokens = s.split(" ").map((token) => {
    if (SPELLING[token]) return SPELLING[token];
    if (ROMAN[token]) return ROMAN[token];
    if (ORDINALS[token]) return ORDINALS[token];
    return token;
  });
  return tokens.join(" ").replace(/\s+/g, " ").trim();
}

function compact(input: string): string {
  return input.replace(/ /g, "");
}

function tokensOf(input: string): string[] {
  return input.split(" ").filter((token) => token && !ARTICLES.has(token));
}

export function damerau(a: string, b: string, limit = 99): number {
  if (a === b) return 0;
  const al = a.length;
  const bl = b.length;
  if (Math.abs(al - bl) > limit) return limit + 1;
  if (al === 0) return bl;
  if (bl === 0) return al;

  // Three distinct rows. A two-buffer swap aliases the transposition row with the row being written.
  let older = new Array<number>(bl + 1);
  let prev = new Array<number>(bl + 1);
  let curr = new Array<number>(bl + 1);
  for (let j = 0; j <= bl; j++) prev[j] = j;

  for (let i = 1; i <= al; i++) {
    curr[0] = i;
    let rowMin = curr[0];
    for (let j = 1; j <= bl; j++) {
      const cost = a[i - 1] === b[j - 1] ? 0 : 1;
      let value = Math.min(prev[j] + 1, curr[j - 1] + 1, prev[j - 1] + cost);
      if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) {
        value = Math.min(value, older[j - 2] + 1);
      }
      curr[j] = value;
      if (value < rowMin) rowMin = value;
    }
    if (rowMin > limit) return limit + 1;
    const spare = older;
    older = prev;
    prev = curr;
    curr = spare;
  }
  return prev[bl];
}

function typoBudget(length: number): number {
  if (length <= 4) return 0;
  if (length <= 10) return 1;
  return 2;
}

function stripNameSuffixes(parts: string[]): string[] {
  const copy = [...parts];
  while (copy.length > 1 && NAME_SUFFIXES.has(copy[copy.length - 1])) copy.pop();
  return copy;
}

function surnameOf(normalizedAnswer: string): string | null {
  const parts = stripNameSuffixes(tokensOf(normalizedAnswer));
  if (parts.length < 2) return null;
  return parts[parts.length - 1] ?? null;
}

function covers(answerNorm: string, userNorm: string, questionNorm: string): boolean {
  const answerTokens = tokensOf(answerNorm);
  const userTokens = tokensOf(userNorm);
  if (answerTokens.length === 0 || userTokens.length === 0) return false;
  const answerSet = new Set(answerTokens);
  if (!answerTokens.every((token) => userTokens.includes(token))) return false;
  const questionTokens = new Set(tokensOf(questionNorm));
  const extras = userTokens.filter((token) => !answerSet.has(token) && !EXTRA_FILLERS.has(token));
  return extras.every((token) => questionTokens.has(token));
}

function digitsClash(userNorm: string, answerNorm: string): boolean {
  const userDigits = userNorm.split(" ").filter((token) => /^\d+$/.test(token));
  const answerDigits = answerNorm.split(" ").filter((token) => /^\d+$/.test(token));
  if (answerDigits.length === 0) return false;
  if (userDigits.length !== answerDigits.length) return true;
  return userDigits.some((token, index) => token !== answerDigits[index]);
}

function coreUser(userNorm: string, answerNorm: string, questionNorm: string): string {
  const answerTokens = new Set(tokensOf(answerNorm));
  const questionTokens = new Set(tokensOf(questionNorm));
  const kept = tokensOf(userNorm).filter((token) => {
    if (answerTokens.has(token)) return true;
    if (EXTRA_FILLERS.has(token)) return false;
    if (questionTokens.has(token)) return false;
    return true;
  });
  return kept.join(" ");
}

const NUMBER_NOISE = new Set([
  "about",
  "approximately",
  "roughly",
  "exactly",
  "around",
  "just",
  "celsius",
  "fahrenheit",
  "degrees",
  "degree",
  "percent",
  "per",
  "cent",
]);

const YEAR_ZERO = new Set(["oh", "o", "zero"]);

function normalizeNumberToken(token: string): string {
  if (token === "fourty") return "forty";
  return token;
}

function cleanNumberPhrase(user: string): string {
  return foldChars(user)
    .toLowerCase()
    .replace(/,/g, "")
    .replace(/[-–—]/g, " ")
    .replace(/[^a-z0-9]+/g, " ")
    .replace(/\s+/g, " ")
    .trim();
}

function parseNumberWords(phrase: string): number | null {
  const tokens = phrase
    .split(" ")
    .filter((token) => token && token !== "and")
    .map(normalizeNumberToken);
  if (tokens.length === 0) return null;
  if (tokens.length === 1 && /^\d+$/.test(tokens[0])) return Number(tokens[0]);
  if (tokens.some((token) => /^\d+$/.test(token))) return null;

  let total = 0;
  let current = 0;
  let seen = false;
  for (const token of tokens) {
    if (token in ONES) {
      current += ONES[token];
      seen = true;
    } else if (token in TENS) {
      current += TENS[token];
      seen = true;
    } else if (token === "hundred") {
      current = (current || 1) * 100;
      seen = true;
    } else if (token === "thousand") {
      total += (current || 1) * 1000;
      current = 0;
      seen = true;
    } else {
      return null;
    }
  }
  if (!seen) return null;
  return total + current;
}

function applySign(value: number | null, user: string): number | null {
  if (value === null) return null;
  const trimmed = user.trim().toLowerCase();
  if (/^(-|minus\b|negative\b)/.test(trimmed)) return -Math.abs(value);
  return value;
}

function parseSpokenYear(phrase: string): number | null {
  const tokens = phrase.split(" ").filter((token) => token && token !== "and").map(normalizeNumberToken);
  if (tokens.length === 0) return null;

  if (tokens[0] === "two" && tokens[1] === "thousand") {
    const tail = tokens.slice(2).join(" ");
    if (!tail) return 2000;
    const extra = parseNumberWords(tail);
    if (extra === null || extra < 0 || extra >= 1000) return null;
    return 2000 + extra;
  }

  const full = parseNumberWords(tokens.join(" "));
  if (full !== null && full >= 1000 && full <= 2999) return full;

  if (tokens.length >= 2) {
    const headVal = ONES[tokens[0]] ?? TENS[tokens[0]] ?? null;
    if (headVal === null || headVal < 10 || headVal > 29) return null;

    if (
      tokens.length >= 3 &&
      YEAR_ZERO.has(tokens[1]) &&
      tokens[2] in ONES &&
      ONES[tokens[2]] < 10
    ) {
      return headVal * 100 + ONES[tokens[2]];
    }

    const tail = parseNumberWords(tokens.slice(1).join(" "));
    if (tail !== null && tail >= 0 && tail <= 99) return headVal * 100 + tail;
  }
  return null;
}

function parseLooseNumber(user: string, question: string): number | null {
  const cleaned = cleanNumberPhrase(user);
  const direct = parseNumberWords(cleaned);
  if (
    direct !== null &&
    cleaned
      .split(" ")
      .every(
        (token) =>
          token === "and" ||
          token === "minus" ||
          token === "negative" ||
          token in ONES ||
          token in TENS ||
          token === "hundred" ||
          token === "thousand" ||
          /^\d+$/.test(token),
      )
  ) {
    return applySign(direct, user);
  }
  const questionTokens = new Set(tokensOf(normalize(question)));
  const kept = cleaned
    .split(" ")
    .filter(
      (token) =>
        token &&
        token !== "minus" &&
        token !== "negative" &&
        !questionTokens.has(token) &&
        !NUMBER_NOISE.has(token) &&
        !ARTICLES.has(token),
    );
  return applySign(parseNumberWords(kept.join(" ")), user);
}

const YEAR_NOISE = new Set([
  "ad",
  "bc",
  "bce",
  "ce",
  "circa",
  "c",
  "around",
  "about",
  "in",
  "year",
  "the",
]);

function extractYears(user: string): number[] {
  const spaced = user.replace(/[^\d]+/g, " ").trim();
  if (spaced) {
    const fromDigits = spaced
      .split(/\s+/)
      .filter((part) => /^\d{3,4}$/.test(part))
      .map(Number);
    if (fromDigits.length > 0) return fromDigits;
  }

  const kept = cleanNumberPhrase(user)
    .split(" ")
    .filter(
      (token) =>
        token && !YEAR_NOISE.has(token) && !NUMBER_NOISE.has(token) && !ARTICLES.has(token),
    );
  const spoken = parseSpokenYear(kept.join(" "));
  return spoken !== null ? [spoken] : [];
}

const SUBSCRIPTS = "₀₁₂₃₄₅₆₇₈₉";
const SUPERSCRIPTS = "⁰¹²³⁴⁵⁶⁷⁸⁹";

function normalizeFormula(input: string, zeroAsOh: boolean): string {
  let s = foldChars(input).toLowerCase().normalize("NFD").replace(/\p{M}/gu, "");
  for (let i = 0; i < 10; i++) {
    s = s.replaceAll(SUBSCRIPTS[i], String(i));
    s = s.replaceAll(SUPERSCRIPTS[i], String(i));
  }
  s = s.replace(/[^a-z0-9]+/g, "");
  if (zeroAsOh) s = s.replace(/0/g, "o");
  return s;
}

function finish(
  status: MatchResult["status"],
  via: MatchResult["via"],
  canonical: string,
  matched?: string,
): MatchResult {
  return { status, via, canonical, matched };
}

export function matchAnswer(raw: string, question: Pick<Question, "prompt" | "answers" | "kind" | "surname">): MatchResult {
  const canonical = question.answers[0] ?? "";
  const userRaw = raw.trim();
  if (!userRaw) return finish("wrong", "none", canonical);

  const kind = question.kind;
  const questionNorm = normalize(question.prompt);

  if (kind === "year") {
    const expected = Number(String(canonical).replace(/[^\d]/g, ""));
    const years = extractYears(userRaw);
    if (years.includes(expected)) return finish("correct", "exact", canonical, canonical);
    if (years.some((year) => Math.abs(year - expected) === 1)) return finish("close", "near", canonical);
    return finish("wrong", "none", canonical);
  }

  if (kind === "number") {
    const expected = Number(String(canonical).replace(/,/g, ""));
    const parsed = parseLooseNumber(userRaw, question.prompt);
    if (parsed === null || Number.isNaN(expected)) return finish("wrong", "none", canonical);
    if (parsed === expected) return finish("correct", "exact", canonical, canonical);
    if (Math.abs(parsed - expected) === 1) return finish("close", "near", canonical);
    return finish("wrong", "none", canonical);
  }

  if (kind === "formula") {
    const expected = normalizeFormula(canonical, false);
    const zeroAsOh = !expected.includes("0");
    const given = normalizeFormula(userRaw, zeroAsOh);
    if (given && given === expected) return finish("correct", "exact", canonical, canonical);
    for (const answer of question.answers.slice(1)) {
      if (given === normalizeFormula(answer, false)) return finish("correct", "alias", canonical, answer);
    }
    return finish("wrong", "none", canonical);
  }

  const userNorm = normalize(userRaw);
  if (!userNorm) return finish("wrong", "none", canonical);

  const prepared = question.answers.map((answer) => ({
    answer,
    norm: normalize(answer),
  }));

  for (const item of prepared) {
    if (!item.norm) continue;
    if (userNorm === item.norm || compact(userNorm) === compact(item.norm)) {
      const via = item.answer === canonical || item.norm === prepared[0]?.norm ? "exact" : "alias";
      return finish("correct", via, canonical, item.answer);
    }
  }

  for (const item of prepared) {
    if (!item.norm) continue;
    const focused = coreUser(userNorm, item.norm, questionNorm);
    if (focused && (focused === item.norm || compact(focused) === compact(item.norm))) {
      return finish("correct", "contained", canonical, item.answer);
    }
    if (covers(item.norm, userNorm, questionNorm)) {
      return finish("correct", "contained", canonical, item.answer);
    }
  }

  if (kind === "short") {
    for (const item of prepared) {
      const budget = item.norm.length >= 6 ? 1 : 0;
      if (budget && damerau(compact(userNorm), compact(item.norm), budget) <= budget) {
        return finish("correct", "typo", canonical, item.answer);
      }
    }
    return finish("wrong", "none", canonical);
  }

  let nearest = Number.POSITIVE_INFINITY;
  let nearestLength = userNorm.length;
  for (const item of prepared) {
    if (!item.norm || digitsClash(userNorm, item.norm)) continue;
    const focused = coreUser(userNorm, item.norm, questionNorm) || userNorm;
    const budget = typoBudget(Math.max(focused.length, item.norm.length));
    const distance = damerau(focused, item.norm, budget + 1);
    const compactDistance = damerau(compact(focused), compact(item.norm), budget + 1);
    const best = Math.min(distance, compactDistance);
    if (best <= budget && budget > 0) return finish("correct", "typo", canonical, item.answer);
    if (best < nearest) {
      nearest = best;
      nearestLength = Math.max(focused.length, item.norm.length);
    }
  }

  if (kind === "name" && question.surname !== false) {
    const surnames = new Set<string>();
    const allTokens = new Set<string>();
    for (const item of prepared) {
      for (const token of stripNameSuffixes(tokensOf(item.norm))) {
        if (!PARTICLES.has(token)) allTokens.add(token);
      }
      const surname = surnameOf(item.norm);
      if (surname && surname.length >= 4) surnames.add(surname);
    }
    const userCore = tokensOf(userNorm).filter((token) => !EXTRA_FILLERS.has(token) && !PARTICLES.has(token));
    const meaningful = userCore.filter((token) => !tokensOf(questionNorm).includes(token));
    if (
      meaningful.length > 0 &&
      meaningful.every((token) => allTokens.has(token)) &&
      meaningful.some((token) => surnames.has(token))
    ) {
      const hit = prepared.find((item) => {
        const surname = surnameOf(item.norm);
        return surname ? meaningful.includes(surname) : false;
      });
      return finish("correct", "surname", canonical, hit?.answer ?? canonical);
    }
  }

  const nearBudget = typoBudget(nearestLength);
  const lengthGap = Math.abs(userNorm.length - normalize(canonical).length);
  if (nearest === nearBudget + 1 && nearestLength >= 5 && lengthGap <= 1) {
    return finish("close", "near", canonical);
  }
  return finish("wrong", "none", canonical);
}

export function distinctAlternatives(answers: string[]): string[] {
  if (answers.length < 2) return [];
  const canon = normalize(answers[0] ?? "");
  const seen = new Set<string>([canon]);
  const extras: string[] = [];
  for (const answer of answers.slice(1)) {
    const norm = normalize(answer);
    if (!norm || seen.has(norm)) continue;
    seen.add(norm);
    if (damerau(norm, canon, 3) <= 2 && compact(norm) !== compact(canon)) continue;
    if (damerau(compact(norm), compact(canon), 3) <= 2) continue;
    extras.push(answer);
  }
  return extras;
}
