import assert from "node:assert/strict";
import { describe, it } from "node:test";
import { matchAnswer } from "./match.ts";
import type { Question } from "./types.ts";

function question(partial: Partial<Question> & Pick<Question, "prompt" | "answers">): Question {
  return {
    id: "t",
    category: "Miscellaneous",
    difficulty: 1,
    kind: "text",
    ...partial,
    choices: partial.choices ?? ["", "", "", ""],
  };
}

function accepted(prompt: string, answers: string[], input: string, kind: Question["kind"] = "text", surname?: boolean) {
  const result = matchAnswer(input, question({ prompt, answers, kind, surname }));
  assert.equal(result.status, "correct", `${input} should pass for ${answers.join(" / ")} (${result.status} ${result.via})`);
}

function rejected(prompt: string, answers: string[], input: string, kind: Question["kind"] = "text") {
  const result = matchAnswer(input, question({ prompt, answers, kind }));
  assert.notEqual(result.status, "correct", `${input} should not pass for ${answers.join(" / ")}`);
}

describe("typed answers", () => {
  it("ignores case, accents, punctuation, and articles", () => {
    accepted("What is the capital of France?", ["Paris"], "  paris ");
    accepted("What is the capital of France?", ["Paris"], "Paris, France");
    accepted("What is the capital of Peru?", ["Lima"], "Lima!");
    accepted("What is the capital of São Tomé and Príncipe?", ["São Tomé"], "Sao Tome");
    accepted("Where is the seat of government of the Netherlands?", ["The Hague"], "Hague");
    accepted("What is the capital of Russia?", ["Saint Petersburg"], "St. Petersburg", "place");
    accepted("Who wrote Frankenstein?", ["Mary Shelley"], "mary shelley", "name");
    accepted(
      "Which capital is marked on this map?",
      ["Copenhagen", "København", "Kobenhavn"],
      "Copenhagen",
      "place",
    );
    accepted(
      "Which capital is marked on this map?",
      ["Copenhagen", "København", "Kobenhavn"],
      "København",
      "place",
    );
    accepted("Which capital is marked on this map?", ["Vienna", "Wien"], "Wien", "place");
    accepted("Which country is highlighted on this map?", ["Germany", "Deutschland"], "Deutschland", "place");
  });

  it("allows a typo but not a different country", () => {
    accepted("What is the capital of France?", ["Paris"], "Parris");
    accepted("What is the capital of the US state of Arizona?", ["Phoenix"], "Pheonix", "place");
    accepted("What is the capital of New Zealand?", ["Wellington"], "Welington");
    accepted("What is the capital of New Zealand?", ["Wellington"], "Welilngton", "place");
    accepted("What is the capital of Burkina Faso?", ["Ouagadougou"], "Ouagadougu");
    rejected("What is the capital of Iran?", ["Tehran"], "Iraq");
    rejected("Which country has Baghdad as its capital?", ["Iraq"], "Iran", "place");
    rejected("What is the capital of Austria?", ["Vienna"], "Australia");
    rejected("Which country has Vienna as its capital?", ["Austria"], "Australia", "place");
    rejected("Which country has Ljubljana as its capital?", ["Slovenia"], "Slovakia", "place");
    rejected("What is the capital of Nigeria?", ["Abuja"], "Niger");
    rejected("What is the capital of Mali?", ["Bamako"], "Malawi");
    rejected("What is the capital of Mexico?", ["Mexico City"], "New Mexico", "place");
    rejected("Which country has Mexico City as its capital?", ["Mexico"], "New Mexico", "place");
  });

  it("accepts surnames, aliases, and either of two answers", () => {
    accepted("Who wrote Hamlet?", ["William Shakespeare"], "Shakespeare", "name");
    accepted("Who composed The Magic Flute?", ["Wolfgang Amadeus Mozart"], "Mozart", "name");
    rejected("Who composed The Magic Flute?", ["Wolfgang Amadeus Mozart"], "Wolfgang", "name");
    accepted("Name one founder of Microsoft.", ["Bill Gates", "Paul Allen"], "Allen", "name");
    accepted("Name one founder of Microsoft.", ["Bill Gates", "Paul Allen"], "Gates and Allen", "name");
    accepted("Name one moon of Mars.", ["Phobos", "Deimos"], "Deimos");
    accepted("Who was the 16th US president?", ["Abraham Lincoln"], "Lincoln", "name");
    const harrison = matchAnswer(
      "Harrison",
      question({
        prompt: "Who was the 9th president of the United States?",
        answers: ["William Henry Harrison"],
        kind: "name",
        surname: false,
      }),
    );
    assert.notEqual(harrison.status, "correct");
    accepted("Who was the 9th president of the United States?", ["William Henry Harrison"], "William Henry Harrisson", "name");
  });

  it("keeps monarch numbers distinct and folds roman numerals", () => {
    accepted("Who was England's monarch in 1588?", ["Elizabeth I"], "Elizabeth the First", "name");
    accepted("Who was England's monarch in 1588?", ["Elizabeth I"], "Elizabeth 1", "name");
    rejected("Who was England's monarch in 1588?", ["Elizabeth I"], "Elizabeth", "name");
    rejected("Who was England's monarch in 1588?", ["Elizabeth I"], "Elizabeth II", "name");
    accepted("What was the global conflict of 1939 to 1945?", ["World War II"], "WW2");
    accepted("What was the global conflict of 1939 to 1945?", ["World War II"], "the Second World War");
    rejected("What was the global conflict of 1939 to 1945?", ["World War II"], "World War I");
  });

  it("marks years and numbers strictly, with a near miss", () => {
    const hastings = matchAnswer("AD 1066", question({ prompt: "In which year was the Battle of Hastings?", answers: ["1066"], kind: "year" }));
    assert.equal(hastings.status, "correct");
    const spokenHastings = matchAnswer(
      "ten sixty six",
      question({ prompt: "In which year was the Battle of Hastings?", answers: ["1066"], kind: "year" }),
    );
    assert.equal(spokenHastings.status, "correct");
    const off = matchAnswer("1065", question({ prompt: "In which year was the Battle of Hastings?", answers: ["1066"], kind: "year" }));
    assert.equal(off.status, "close");
    const apollo = matchAnswer(
      "nineteen sixty nine",
      question({ prompt: "In which year did Apollo 11 land on the Moon?", answers: ["1969"], kind: "year" }),
    );
    assert.equal(apollo.status, "correct");
    const apolloClose = matchAnswer(
      "nineteen sixty eight",
      question({ prompt: "In which year did Apollo 11 land on the Moon?", answers: ["1969"], kind: "year" }),
    );
    assert.equal(apolloClose.status, "close");
    const millennium = matchAnswer(
      "two thousand and one",
      question({ prompt: "In which year?", answers: ["2001"], kind: "year" }),
    );
    assert.equal(millennium.status, "correct");
    const ohFive = matchAnswer(
      "nineteen oh five",
      question({ prompt: "In which year?", answers: ["1905"], kind: "year" }),
    );
    assert.equal(ohFive.status, "correct");
    const bones = matchAnswer("two hundred and six", question({ prompt: "How many bones are in the adult human body?", answers: ["206"], kind: "number" }));
    assert.equal(bones.status, "correct");
    const hyphen = matchAnswer("twenty-six", question({ prompt: "How many letters?", answers: ["26"], kind: "number" }));
    assert.equal(hyphen.status, "correct");
    const eleven = matchAnswer("eleven", question({ prompt: "How many players are on a football team?", answers: ["11"], kind: "number" }));
    assert.equal(eleven.status, "correct");
    const twelve = matchAnswer("12", question({ prompt: "How many players are on a football team?", answers: ["11"], kind: "number" }));
    assert.equal(twelve.status, "close");
    const misspelt = matchAnswer("fourty", question({ prompt: "How many?", answers: ["40"], kind: "number" }));
    assert.equal(misspelt.status, "correct");
  });

  it("reads chemical formulas generously", () => {
    accepted("What is the chemical formula of water?", ["H2O"], "h2o", "formula");
    accepted("What is the chemical formula of water?", ["H2O"], "H20", "formula");
    accepted("What is the chemical formula of carbon dioxide?", ["CO2"], "C02", "formula");
    rejected("What is the chemical symbol for gold?", ["Au"], "Ag", "short");
    accepted("What is the chemical symbol for gold?", ["Au"], "AU", "short");
    rejected("What is the ISO code for the United Kingdom?", ["GB"], "UK", "short");
  });

  it("folds British spelling", () => {
    accepted("What metal has the symbol Al?", ["Aluminium"], "aluminum");
    accepted("Name the colour of a ripe tomato.", ["red"], "red");
  });

  it("does not accept an empty answer", () => {
    rejected("What is the capital of France?", ["Paris"], "   ");
  });
});
