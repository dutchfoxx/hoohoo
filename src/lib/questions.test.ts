import assert from "node:assert/strict";
import { describe, it } from "node:test";
import { existsSync, readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";
import { matchAnswer } from "./match.ts";
import { bucketKey, dealRound, difficultyTargets, hidesStake, poolFor, sectionKey } from "./quiz.ts";
import {
  AUDIO_TOPICS,
  CATEGORIES,
  GENERAL_CATEGORIES,
  IMAGE_TOPICS,
  MAP_TOPICS,
  MAX_DIFFICULTY,
  type Question,
} from "./types.ts";

const questions = JSON.parse(
  readFileSync(new URL("../data/questions.json", import.meta.url), "utf8"),
) as Question[];
const publicRoot = join(dirname(fileURLToPath(import.meta.url)), "../../public");

describe("question bank", () => {
  it("has at least 500 general questions and large Images and Maps banks, ranked 1 to 5", () => {
    const general = questions.filter(
      (question) =>
        question.category !== "Maps" &&
        question.category !== "Images" &&
        question.category !== "Audio",
    );
    const maps = questions.filter((question) => question.category === "Maps");
    const images = questions.filter((question) => question.category === "Images");
    assert.ok(general.length >= 500, `general bank has only ${general.length}`);
    assert.ok(maps.length >= 400, `Maps has only ${maps.length} questions`);
    assert.ok(images.length >= 32, `Images has only ${images.length} questions`);
    const ids = new Set(questions.map((question) => question.id));
    assert.equal(ids.size, questions.length);
    const prompts = new Set(general.map((question) => question.prompt.toLowerCase()));
    assert.equal(prompts.size, general.length);

    for (const question of questions) {
      assert.ok(CATEGORIES.includes(question.category), question.category);
      assert.ok(question.difficulty >= 1 && question.difficulty <= MAX_DIFFICULTY);
      assert.ok(question.answers.length > 0);
      assert.equal(question.choices.length, 4, `missing choices: ${question.prompt}`);
      assert.equal(question.choices[0], question.answers[0], question.prompt);
      assert.ok(question.prompt.endsWith("?"), question.prompt);
      assert.ok(question.note && question.note.trim().length >= 40, `thin note: ${question.prompt}`);
      assert.ok(!/natural earth/i.test(question.note ?? ""), `boilerplate note: ${question.family}`);
      if (question.category === "Maps") {
        assert.ok(
          question.topic && (MAP_TOPICS as readonly string[]).includes(question.topic),
          question.prompt,
        );
        assert.ok(question.image, `Maps card missing image: ${question.prompt}`);
        assert.ok(
          existsSync(join(publicRoot, question.image.replace(/^\//, ""))),
          `missing file for ${question.image}`,
        );
      }
      if (question.category === "Images") {
        assert.ok(
          question.topic && (IMAGE_TOPICS as readonly string[]).includes(question.topic),
          question.prompt,
        );
        assert.ok(question.image, `Images card missing image: ${question.prompt}`);
        assert.ok(
          question.image.startsWith("/images/"),
          `Images card needs a local path: ${question.prompt}`,
        );
        assert.ok(
          existsSync(join(publicRoot, question.image.replace(/^\//, ""))),
          `missing file for ${question.image}`,
        );
      }
      if (question.category === "Audio") {
        assert.ok(
          question.topic && (AUDIO_TOPICS as readonly string[]).includes(question.topic),
          question.prompt,
        );
        assert.ok(question.audio, `Audio card missing clip: ${question.family}`);
        assert.ok(
          question.audio.startsWith("/audio/"),
          `Audio card needs a local path: ${question.family}`,
        );
        assert.ok(
          existsSync(join(publicRoot, question.audio.replace(/^\//, ""))),
          `missing file for ${question.audio}`,
        );
        assert.ok(
          question.difficulty >= 1 && question.difficulty <= 5,
          `Audio level out of range: ${question.family}`,
        );
      }
    }

    for (const category of GENERAL_CATEGORIES) {
      const inCategory = questions.filter((question) => question.category === category);
      assert.ok(
        inCategory.length >= 33,
        `${category} has ${inCategory.length} questions`,
      );
      for (const level of [1, 2, 3, 4, 5]) {
        const atLevel = inCategory.filter((question) => question.difficulty === level);
        assert.ok(
          atLevel.length >= 2,
          `${category} has only ${atLevel.length} questions at difficulty ${level}`,
        );
      }
    }

    const medicine = questions.filter((question) => question.category === "Medicine");
    assert.ok(medicine.length >= 80, `Medicine has only ${medicine.length}`);
    for (const level of [2, 3, 4]) {
      const atLevel = medicine.filter((question) => question.difficulty === level);
      assert.ok(
        atLevel.length >= 20,
        `Medicine has only ${atLevel.length} questions at difficulty ${level}`,
      );
    }

    for (const topic of IMAGE_TOPICS) {
      const inTopic = images.filter((question) => question.topic === topic);
      assert.ok(inTopic.length >= 8, `Images ${topic} has only ${inTopic.length} questions`);
    }
    const flags = images.filter((question) => question.topic === "Flags");
    assert.ok(flags.length >= 193, `Flags has only ${flags.length} countries`);
    const capitals = maps.filter((question) => question.topic === "Capitals");
    assert.ok(capitals.length >= 80, `Capitals has only ${capitals.length}`);
    for (const question of capitals) {
      const svgPath = join(publicRoot, (question.image ?? "").replace(/^\//, ""));
      assert.ok(
        readFileSync(svgPath, "utf8").includes("capital-arrow"),
        `capital map missing arrow: ${question.family}`,
      );
    }
    const pins = maps.filter((question) => question.topic === "Pin the country");
    assert.ok(pins.length >= 80, `Pin the country has only ${pins.length} questions`);
    const pinCaps = maps.filter((question) => question.topic === "Pin the capital");
    assert.ok(pinCaps.length >= 80 && pinCaps.length <= 100, `Pin the capital has ${pinCaps.length}`);
    const obscureCaps = ["NRU", "TUV", "AND", "VAT", "SMR", "PLW", "KIR", "IOT", "FLK"];
    for (const code of obscureCaps) {
      assert.ok(
        !pinCaps.some((question) => question.pinTarget === code),
        `obscure pin-capital still in bank: ${code}`,
      );
    }
    for (const question of pinCaps) {
      assert.equal(question.pinMax, 100, `pin capital max: ${question.family}`);
      assert.ok(question.pinTarget, `pin capital missing target: ${question.family}`);
      assert.ok(question.image?.startsWith("/maps/pincap-"), question.family);
    }
    const features = maps.filter((question) => question.topic === "Geographic features");
    assert.ok(features.length >= 90, `Geographic features has only ${features.length}`);
    for (const level of [1, 2, 3, 4, 5]) {
      const atLevel = features.filter((question) => question.difficulty === level).length;
      assert.ok(atLevel >= 12, `Geographic features level ${level} has only ${atLevel}`);
    }
    const water = maps.filter((question) => question.topic === "Rivers & Lakes");
    assert.ok(water.length >= 80, `Rivers & Lakes has only ${water.length} questions`);
    const obscureLakes = ["Nettilling", "Kuyto", "Wholdaia", "Yathkyed", "Akkajaure"];
    for (const name of obscureLakes) {
      assert.ok(
        !water.some((question) => question.answers.some((answer) => answer.includes(name))),
        `obscure lake still in bank: ${name}`,
      );
    }
    assert.equal(
      water.filter((question) => question.family?.startsWith("maps:lake:") && question.difficulty >= 5)
        .length,
      0,
      "Lakes in Rivers & Lakes should not sit at difficulty 5",
    );
    for (const question of pins) {
      assert.ok(question.pinTarget, `pin card missing target: ${question.prompt}`);
    }
    assert.equal(
      new Set(flags.map((question) => question.family)).size,
      flags.length,
      "Flags families must be unique",
    );
    for (const topic of ["People", "Landmarks", "Art pieces"] as const) {
      const cards = images.filter((question) => question.topic === topic);
      assert.ok(cards.length >= 90, `${topic} has only ${cards.length} questions`);
      for (const level of [1, 2, 3, 4, 5]) {
        const atLevel = cards.filter((question) => question.difficulty === level).length;
        assert.ok(atLevel >= 12, `${topic} level ${level} has only ${atLevel}`);
      }
    }
    const artPieces = images.filter((question) => question.topic === "Art pieces");
    for (const card of artPieces) {
      const artist = card.fields?.find((field) => field.key === "artist");
      assert.ok(artist, `Art piece missing artist: ${card.answers[0]}`);
      assert.equal(artist.choices.length, 4, card.answers[0]);
      assert.equal(artist.choices[0], artist.answers[0], card.answers[0]);
      assert.ok(artist.answers[0], card.answers[0]);
    }
    const animals = images.filter((question) => question.topic === "Animals");
    assert.ok(animals.length >= 48, `Animals has only ${animals.length} questions`);
    for (const level of [1, 2, 3, 4, 5]) {
      const atLevel = animals.filter((question) => question.difficulty === level).length;
      assert.ok(atLevel >= 8, `Animals level ${level} has only ${atLevel}`);
    }
    for (const question of animals) {
      assert.equal(question.prompt, "Which animal is this?");
      assert.ok(
        question.image?.startsWith("/images/animals/"),
        `animal image path: ${question.family}`,
      );
    }
    const brands = images.filter((question) => question.topic === "Brands");
    assert.ok(brands.length >= 90, `Brands has only ${brands.length} questions`);
    for (const level of [1, 2, 3, 4, 5]) {
      const atLevel = brands.filter((question) => question.difficulty === level).length;
      assert.ok(atLevel >= 10, `Brands level ${level} has only ${atLevel}`);
    }
    const thimphu = maps.find((question) => question.family === "maps:capital:btn");
    assert.ok(thimphu, "Thimphu capital map missing");
    assert.deepEqual(
      [...thimphu.choices.slice(1)].sort(),
      ["Lilongwe", "Maseru", "Mbabane"],
    );
    for (const easy of ["Nicosia", "Islamabad", "Beirut"]) {
      assert.ok(!thimphu.choices.includes(easy), `Thimphu foil still too easy: ${easy}`);
    }
    const chile = images.find((question) => question.family === "img:flag:cl");
    assert.ok(chile, "Chile flag missing");
    assert.ok(!chile.choices.includes("Texas"), "Chile foil is still a US state");
    const noether = images.find((question) => question.answers[0] === "Emmy Noether");
    assert.ok(noether, "Emmy Noether missing");
    assert.ok(!noether.choices.includes("Amalie Emmy"), "Noether foil is her own given names");
    assert.ok(
      !images.some((question) => JSON.stringify(question).includes("Arnolfini? skip")),
      "debug art title still in the bank",
    );
    const wordmarkFamilies = [
      "img:brand:coca-cola",
      "img:brand:fedex",
      "img:brand:uber",
      "img:brand:ikea",
      "img:brand:lego",
      "img:brand:harrods",
      "img:brand:prada",
      "img:brand:nintendo",
    ];
    for (const family of wordmarkFamilies) {
      assert.ok(
        !brands.some((question) => question.family === family),
        `wordmark brand still in bank: ${family}`,
      );
    }
    for (const question of brands) {
      assert.ok(
        question.image?.startsWith("/images/brands/"),
        `brand image path: ${question.family}`,
      );
    }
    for (const level of [1, 2, 3, 4, 5]) {
      const atLevel = images.filter((question) => question.difficulty === level);
      assert.ok(atLevel.length >= 2, `Images has only ${atLevel.length} questions at difficulty ${level}`);
    }
    for (const topic of MAP_TOPICS) {
      const inTopic = maps.filter((question) => question.topic === topic);
      assert.ok(inTopic.length >= 8, `Maps ${topic} has only ${inTopic.length} questions`);
    }
    for (const level of [1, 2, 3, 4, 5]) {
      const atLevel = maps.filter((question) => question.difficulty === level);
      assert.ok(atLevel.length >= 2, `Maps has only ${atLevel.length} questions at difficulty ${level}`);
    }
  });

  it("spreads language cards 1–5 and keeps same-family four-choice foils", () => {
    const audio = questions.filter((question) => question.category === "Audio");
    const imageLang = questions.filter(
      (question) => question.category === "Images" && question.topic === "Languages",
    );
    assert.ok(audio.length >= 43, `Audio has only ${audio.length} questions`);
    assert.ok(
      audio.every((question) => question.topic === "Languages"),
      "Audio should only have Languages for now",
    );
    assert.ok(audio.every((question) => question.prompt === "Which language is this?"));
    assert.ok(audio.every((question) => hidesStake(question)));
    assert.ok(imageLang.every((question) => hidesStake(question)));
    for (const level of [1, 2, 3, 4, 5]) {
      assert.ok(
        audio.filter((question) => question.difficulty === level).length >= 7,
        `Audio level ${level} is thin`,
      );
      assert.ok(
        imageLang.filter((question) => question.difficulty === level).length >= 8,
        `Images Languages level ${level} is thin`,
      );
    }
    const audioLevel = Object.fromEntries(audio.map((question) => [question.answers[0], question.difficulty]));
    const imageLevel = Object.fromEntries(
      imageLang.map((question) => [question.answers[0], question.difficulty]),
    );
    assert.equal(audioLevel.French, 1);
    assert.equal(audioLevel.Spanish, 1);
    assert.ok((audioLevel.Danish ?? 0) >= 4, "Danish should sit with the Scandinavian cluster");
    assert.ok((audioLevel.Latvian ?? 0) >= 4, "Latvian should sit with the Baltic cluster");
    assert.equal(audioLevel.Afrikaans, 5);
    assert.equal(imageLevel.French, 1);
    assert.equal(imageLevel.Chinese, 1);
    assert.equal(imageLevel.Korean, 1);
    assert.ok((imageLevel.Swedish ?? 0) >= 4, "Swedish writing should not be an easy Latin giveaway");
    assert.equal(imageLevel.Lao, 5);

    const germanic = new Set([
      "Danish",
      "Norwegian",
      "Swedish",
      "Dutch",
      "German",
      "Afrikaans",
      "Luxembourgish",
    ]);
    const romance = new Set(["French", "Spanish", "Italian", "Portuguese", "Catalan", "Romanian"]);
    const slavic = new Set(["Polish", "Russian", "Bulgarian", "Serbian or Croatian", "Czech or Slovak"]);
    const uralic = new Set(["Finnish", "Estonian", "Hungarian"]);
    const byAnswer = new Map(audio.map((question) => [question.answers[0], question]));

    const swedish = byAnswer.get("Swedish");
    assert.ok(swedish);
    assert.ok(!swedish.choices.includes("Finnish"), "Swedish foil is still Finnish");
    assert.ok(
      swedish.choices.slice(1).every((choice) => germanic.has(choice)),
      `Swedish foils left the family: ${swedish.choices.slice(1).join(", ")}`,
    );

    for (const name of romance) {
      const card = byAnswer.get(name);
      assert.ok(card, `missing ${name}`);
      assert.ok(
        card.choices.slice(1).every((choice) => romance.has(choice)),
        `${name} foils left Romance: ${card.choices.slice(1).join(", ")}`,
      );
    }
    for (const name of germanic) {
      const card = byAnswer.get(name);
      assert.ok(card, `missing ${name}`);
      assert.ok(
        card.choices.slice(1).every((choice) => germanic.has(choice)),
        `${name} foils left Germanic: ${card.choices.slice(1).join(", ")}`,
      );
    }
    for (const name of slavic) {
      const card = byAnswer.get(name);
      assert.ok(card, `missing ${name}`);
      assert.ok(
        card.choices.slice(1).every((choice) => slavic.has(choice)),
        `${name} foils left Slavic: ${card.choices.slice(1).join(", ")}`,
      );
    }
    for (const name of uralic) {
      const card = byAnswer.get(name);
      assert.ok(card, `missing ${name}`);
      const foils = card.choices.slice(1);
      assert.ok(
        foils.filter((choice) => uralic.has(choice)).length >= 2,
        `${name} should keep Uralic siblings: ${foils.join(", ")}`,
      );
    }
    const polish = byAnswer.get("Polish");
    assert.ok(polish?.choices.includes("Czech or Slovak"), "Polish should keep Czech/Slovak as a foil");
    const dutch = byAnswer.get("Dutch");
    assert.ok(dutch?.choices.includes("Afrikaans"), "Dutch should keep Afrikaans as a foil");
    const arabic = byAnswer.get("Arabic");
    assert.ok(arabic?.choices.includes("Hebrew"), "Arabic should keep Hebrew as a foil");
    const hindi = byAnswer.get("Hindi");
    assert.ok(hindi?.choices.includes("Bengali"), "Hindi should keep Bengali as a foil");
    const turkish = byAnswer.get("Turkish");
    assert.ok(turkish?.choices.includes("Kazakh"), "Turkish should keep Kazakh as a foil");
    const filipino = byAnswer.get("Filipino");
    assert.ok(filipino?.choices.includes("Indonesian or Malay"), "Filipino should keep Malay as a foil");
    const latvian = byAnswer.get("Latvian");
    assert.ok(latvian?.choices.includes("Lithuanian"), "Latvian should keep Lithuanian as a foil");
    const finnish = byAnswer.get("Finnish");
    assert.ok(finnish?.choices.includes("Estonian"), "Finnish should keep Estonian as a foil");

    const onlyAudio = {
      categories: [] as (typeof CATEGORIES)[number][],
      imageTopics: [] as (typeof IMAGE_TOPICS)[number][],
      mapTopics: [] as (typeof MAP_TOPICS)[number][],
      audioTopics: [...AUDIO_TOPICS],
      count: 10,
      minDifficulty: 1,
      maxDifficulty: 5,
    };
    assert.equal(poolFor(questions, onlyAudio).length, audio.length);
    assert.ok(
      poolFor(questions, { ...onlyAudio, minDifficulty: 1, maxDifficulty: 2 }).length >= 16,
    );
    const round = dealRound(questions, onlyAudio, rng(4));
    assert.equal(round.length, 10);
    assert.ok(round.every((question) => sectionKey(question) === "Audio"));
  });

  it("calibrates easy warm-ups low and specialist wipeouts high across difficulty bands", () => {
    const byFamily = new Map(questions.map((question) => [question.family, question.difficulty]));
    const atMost = (family: string, level: number) => {
      assert.ok((byFamily.get(family) ?? 99) <= level, `${family} is ${byFamily.get(family)}`);
    };
    const atLeast = (family: string, level: number) => {
      assert.ok((byFamily.get(family) ?? 0) >= level, `${family} is ${byFamily.get(family)}`);
    };

    atMost("geo:italy", 1);
    atMost("sci:mars", 1);
    atMost("lit:sherlock", 1);
    atMost("mus:queen", 1);
    atMost("food:guacamole", 1);
    atMost("treaty:versailles", 1);
    atMost("maps:country:ita", 1);
    atMost("maps:outline:ita", 1);
    atMost("maps:lake:lake-baikal", 1);
    atMost("maps:river:nile", 1);
    atMost("img:brand:nike", 1);
    atMost("img:brand:apple", 1);
    atMost("img:brand:whatsapp", 2);
    atMost("img:brand:olympics", 2);
    atMost("img:brand:toyota", 2);
    atMost("img:brand:ferrari", 2);
    atMost("maps:feature:sahara", 1);
    atMost("maps:feature:alps", 1);

    atLeast("geo:bir-tawil", 5);
    atLeast("lang:hapax", 5);
    atLeast("math:banach-tarski", 5);
    atLeast("myth:ratatoskr", 5);
    atLeast("gk:zarf", 5);
    atLeast("treaty:picquigny", 5);
    atLeast("lit:waste-land", 5);
    atLeast("nat:monarch-butterfly", 4);
    atLeast("maps:country:btn", 4);
    atLeast("maps:country:lso", 4);
    atLeast("maps:outline:btn", 4);
    atLeast("maps:lake:lake-balkhash", 4);
    atLeast("maps:river:kolyma", 5);
    atLeast("img:brand:bugatti", 5);
    atLeast("maps:feature:bab-el-mandeb", 5);
    atLeast("maps:feature:tian-shan", 5);

    const levels12 = questions.filter((q) => q.difficulty >= 1 && q.difficulty <= 2);
    const levels23 = questions.filter((q) => q.difficulty >= 2 && q.difficulty <= 3);
    const levels34 = questions.filter((q) => q.difficulty >= 3 && q.difficulty <= 4);
    const levels45 = questions.filter((q) => q.difficulty >= 4 && q.difficulty <= 5);
    assert.ok(levels12.length >= 150, `levels 1–2 pool too small: ${levels12.length}`);
    assert.ok(levels23.length >= 200, `levels 2–3 pool too small: ${levels23.length}`);
    assert.ok(levels34.length >= 200, `levels 3–4 pool too small: ${levels34.length}`);
    assert.ok(levels45.length >= 150, `levels 4–5 pool too small: ${levels45.length}`);
  });

  it("accepts English and native names for mapped capitals and countries", () => {
    const copenhagen = questions.find((question) => question.family === "maps:capital:dnk");
    assert.ok(copenhagen, "Denmark capital card is missing");
    assert.equal(copenhagen.answers[0], "Copenhagen");
    assert.equal(matchAnswer("Copenhagen", copenhagen).status, "correct");
    assert.equal(matchAnswer("København", copenhagen).status, "correct");
    const vienna = questions.find((question) => question.family === "maps:capital:aut");
    assert.ok(vienna, "Austria capital card is missing");
    assert.equal(matchAnswer("Vienna", vienna).status, "correct");
    assert.equal(matchAnswer("Wien", vienna).status, "correct");
    const germany = questions.find((question) => question.family === "maps:country:deu");
    assert.ok(germany, "Germany country card is missing");
    assert.equal(matchAnswer("Germany", germany).status, "correct");
    assert.equal(matchAnswer("Deutschland", germany).status, "correct");
    const deGaulle = questions.find((question) => question.family === "img:person:charles-de-gaulle");
    assert.ok(deGaulle, "Charles de Gaulle people card is missing");
    assert.equal(matchAnswer("Charles de Gaulle", deGaulle).status, "correct");
    assert.equal(matchAnswer("de Gaulle", deGaulle).status, "correct");
    assert.equal(matchAnswer("General De Gaulle", deGaulle).status, "correct");
    assert.equal(matchAnswer("Général de Gaulle", deGaulle).status, "correct");
    const washington = questions.find((question) => question.family === "img:person:george-washington");
    assert.ok(washington, "George Washington people card is missing");
    assert.equal(matchAnswer("George Washington", washington).status, "correct");
    const messi = questions.find((question) => question.family === "img:person:lionel-messi");
    assert.ok(messi, "Messi people card is missing");
    assert.equal(matchAnswer("Messi", messi).status, "correct");
    const mccartney = questions.find((question) => question.family === "img:person:paul-mccartney");
    assert.ok(mccartney, "Paul McCartney people card is missing");
    assert.equal(matchAnswer("McCartney", mccartney).status, "correct");
    const madonna = questions.find((question) => question.family === "img:person:madonna");
    assert.ok(madonna, "Madonna people card is missing");
    const rhino = questions.find((question) => question.family === "img:animal:rhinoceros");
    assert.ok(rhino, "Rhinoceros animal card is missing");
    assert.equal(matchAnswer("Rhino", rhino).status, "correct");
    const orangutan = questions.find((question) => question.family === "img:animal:orangutan");
    assert.ok(orangutan, "Orangutan animal card is missing");
    const canal = questions.find((question) => question.family === "img:landmark:grand-canal");
    assert.ok(canal, "Grand Canal landmark is missing");
    const trevi = questions.find((question) => question.family === "img:landmark:trevi-fountain");
    assert.ok(trevi, "Trevi Fountain landmark is missing");
    assert.ok(
      !questions.some((question) => question.family === "img:landmark:rapa-nui-orongo"),
      "Orongo is still in the bank",
    );
    assert.ok(
      !questions.some((question) => question.family === "img:landmark:moai-ahu-tongariki"),
      "Ahu Tongariki is still in the bank",
    );
  });

  it("accepts every canonical answer and stored alternative", () => {
    const failures: string[] = [];
    for (const question of questions) {
      for (const answer of question.answers) {
        const result = matchAnswer(answer, question);
        if (result.status !== "correct") {
          failures.push(`${question.prompt} :: ${answer} -> ${result.status}`);
        }
      }
    }
    assert.deepEqual(failures, []);
  });

  it("deals a round inside the chosen band and spreads across subjects and map topics", () => {
    const settings = {
      categories: [...GENERAL_CATEGORIES],
      imageTopics: [] as (typeof IMAGE_TOPICS)[number][],
      mapTopics: [...MAP_TOPICS],
      count: 10,
      minDifficulty: 2,
      maxDifficulty: 3,
    };
    for (let seed = 1; seed <= 30; seed++) {
      const round = dealRound(questions, settings, rng(seed));
      assert.equal(round.length, 10);
      const uniqueBuckets = new Set(round.map((question) => bucketKey(question)));
      assert.equal(uniqueBuckets.size, 10, `expected 10 distinct buckets, got ${uniqueBuckets.size}`);
      for (const question of round) {
        assert.ok(question.difficulty >= 2 && question.difficulty <= 3);
      }
    }
    assert.ok(
      poolFor(questions, {
        ...settings,
        categories: ["Geography"],
        mapTopics: [],
        minDifficulty: 1,
        maxDifficulty: MAX_DIFFICULTY,
      }).length >= 20,
    );
    assert.ok(
      poolFor(questions, { ...settings, categories: [], mapTopics: ["Rivers & Lakes"] }).length >= 8,
    );
  });

  it("sprinkles Easy, Medium, Hard, and Mix instead of even-splitting the band", () => {
    assert.deepEqual(
      [...difficultyTargets(10, 1, 3)].sort((left, right) => left[0] - right[0]),
      [
        [1, 5],
        [2, 4],
        [3, 1],
      ],
    );
    assert.deepEqual(
      [...difficultyTargets(10, 2, 4)].sort((left, right) => left[0] - right[0]),
      [
        [2, 3],
        [3, 5],
        [4, 2],
      ],
    );
    assert.deepEqual(
      [...difficultyTargets(10, 3, 5)].sort((left, right) => left[0] - right[0]),
      [
        [3, 3],
        [4, 5],
        [5, 2],
      ],
    );
    assert.deepEqual(
      [...difficultyTargets(10, 1, 5)].sort((left, right) => left[0] - right[0]),
      [
        [1, 1],
        [2, 3],
        [3, 3],
        [4, 2],
        [5, 1],
      ],
    );

    const deck = [1, 2, 3, 4, 5].flatMap((level) =>
      Array.from({ length: 12 }, (_, index) => {
        const question = card(`L${level}-${index}`, `shape-${level}-${index}`);
        question.difficulty = level;
        return question;
      }),
    );
    const settingsOf = (min: number, max: number, count = 20) => ({
      categories: ["Miscellaneous" as const],
      imageTopics: [] as (typeof IMAGE_TOPICS)[number][],
      mapTopics: [] as (typeof MAP_TOPICS)[number][],
      count,
      minDifficulty: min,
      maxDifficulty: max,
    });
    const countsOf = (min: number, max: number, count: number, seed: number) =>
      countBy(dealRound(deck, settingsOf(min, max, count), rng(seed)), (question) =>
        String(question.difficulty),
      );

    const easy = countsOf(1, 3, 20, 4);
    assert.equal(easy.get("1"), 10);
    assert.equal(easy.get("2"), 7);
    assert.equal(easy.get("3"), 3);
    const medium = countsOf(2, 4, 20, 5);
    assert.equal(medium.get("2"), 6);
    assert.equal(medium.get("3"), 9);
    assert.equal(medium.get("4"), 5);
    const hard = countsOf(3, 5, 20, 6);
    assert.equal(hard.get("3"), 5);
    assert.equal(hard.get("4"), 10);
    assert.equal(hard.get("5"), 5);
    const mix = countsOf(1, 5, 20, 7);
    assert.equal(mix.get("1"), 3);
    assert.equal(mix.get("2"), 5);
    assert.equal(mix.get("3"), 6);
    assert.equal(mix.get("4"), 4);
    assert.equal(mix.get("5"), 2);
  });

  it("spends each question shape and fact once before repeating it", () => {
    const rounds = (settings: {
      categories: (typeof CATEGORIES)[number][];
      imageTopics?: (typeof IMAGE_TOPICS)[number][];
      mapTopics?: (typeof MAP_TOPICS)[number][];
      count: number;
      minDifficulty: number;
      maxDifficulty: number;
    }) => {
      const repeats: string[] = [];
      for (let seed = 1; seed <= 40; seed++) {
        const round = dealRound(
          questions,
          { imageTopics: [], mapTopics: [], ...settings },
          rng(seed),
        );
        assert.equal(round.length, settings.count);
        const seen = new Map<string, number>();
        for (const question of round) {
          if (!question.subtype) continue;
          seen.set(question.subtype, (seen.get(question.subtype) ?? 0) + 1);
        }
        for (const [subtype, count] of seen) {
          if (count > 1) repeats.push(`${subtype} x${count}`);
        }
      }
      return repeats;
    };

    assert.deepEqual(
      rounds({
        categories: [...GENERAL_CATEGORIES],
        mapTopics: [...MAP_TOPICS],
        count: 10,
        minDifficulty: 2,
        maxDifficulty: 3,
      }),
      [],
    );
    assert.deepEqual(
      rounds({
        categories: [...GENERAL_CATEGORIES],
        mapTopics: [...MAP_TOPICS],
        count: 10,
        minDifficulty: 1,
        maxDifficulty: MAX_DIFFICULTY,
      }),
      [],
    );

    const mixed = {
      categories: ["Miscellaneous" as const],
      imageTopics: [] as (typeof IMAGE_TOPICS)[number][],
      mapTopics: [] as (typeof MAP_TOPICS)[number][],
      count: 10,
      minDifficulty: 1,
      maxDifficulty: MAX_DIFFICULTY,
    };
    const goldSymbol = card("gold-symbol", "element-symbol");
    goldSymbol.family = "element:Au";
    const goldAtomic = card("gold-atomic", "element-atomic");
    goldAtomic.family = "element:Au";
    const spread = dealRound(
      [
        goldSymbol,
        goldAtomic,
        ...Array.from({ length: 5 }, (_, index) => card(`fresh-${index}`, `shape-${index}`)),
      ],
      { ...mixed, count: 3 },
      () => 0.1,
    );
    assert.equal(spread.filter((question) => question.family === "element:Au").length, 1);

    const onlyIso = dealRound(
      [
        ...Array.from({ length: 8 }, (_, index) => card(`iso-${index}`, "geo-iso")),
        ...Array.from({ length: 8 }, (_, index) => card(`other-${index}`)),
      ],
      mixed,
      () => 0.2,
    );
    assert.equal(onlyIso.filter((question) => question.subtype === "geo-iso").length, 2);

    const thin = dealRound(
      Array.from({ length: 6 }, (_, index) => card(`only-${index}`, "element-atomic")),
      { ...mixed, count: 6 },
      () => 0.4,
    );
    assert.equal(thin.length, 6);
  });

  it("mixes sections, subjects, and difficulty instead of clustering the fat banks", () => {
    const fullMix = {
      categories: [...GENERAL_CATEGORIES],
      imageTopics: [...IMAGE_TOPICS],
      mapTopics: [...MAP_TOPICS],
      count: 10,
      minDifficulty: 1,
      maxDifficulty: MAX_DIFFICULTY,
    };
    const defaultBand = {
      ...fullMix,
      minDifficulty: 2,
      maxDifficulty: 3,
    };

    for (let seed = 1; seed <= 40; seed++) {
      const round = dealRound(questions, fullMix, rng(seed));
      assert.equal(round.length, 10);

      const sectionCounts = countBy(round, (question) => sectionKey(question));
      assert.equal(sectionCounts.size, 3, `seed ${seed} missed a section`);
      assert.ok(
        Math.max(...sectionCounts.values()) - Math.min(...sectionCounts.values()) <= 1,
        `seed ${seed} section split ${[...sectionCounts]}`,
      );

      const difficultyCounts = countBy(round, (question) => String(question.difficulty));
      const mixTargets = difficultyTargets(10, 1, MAX_DIFFICULTY);
      assert.equal(difficultyCounts.size, 5, `seed ${seed} used ${difficultyCounts.size} levels`);
      for (const [level, target] of mixTargets) {
        const got = difficultyCounts.get(String(level)) ?? 0;
        assert.ok(
          Math.abs(got - target) <= 1,
          `seed ${seed} level ${level} got ${got}, target ${target} (${[...difficultyCounts]})`,
        );
      }
      const threes = difficultyCounts.get("3") ?? 0;
      const fives = difficultyCounts.get("5") ?? 0;
      assert.ok(threes >= fives, `seed ${seed} Mix should sprinkle 3s over 5s: ${[...difficultyCounts]}`);

      const uniqueBuckets = new Set(round.map((question) => bucketKey(question)));
      assert.ok(uniqueBuckets.size >= 8, `seed ${seed} only ${uniqueBuckets.size} subjects`);

      for (let index = 1; index < round.length; index++) {
        assert.notEqual(
          sectionKey(round[index]!),
          sectionKey(round[index - 1]!),
          `seed ${seed} repeated section at ${index}`,
        );
        assert.notEqual(
          round[index]!.difficulty,
          round[index - 1]!.difficulty,
          `seed ${seed} repeated level at ${index}`,
        );
      }
    }

    for (let seed = 1; seed <= 40; seed++) {
      const round = dealRound(questions, defaultBand, rng(seed));
      const sectionCounts = countBy(round, (question) => sectionKey(question));
      const difficultyCounts = countBy(round, (question) => String(question.difficulty));
      assert.equal(sectionCounts.size, 3, `band seed ${seed} missed a section`);
      assert.equal(difficultyCounts.size, 2, `band seed ${seed} missed a level`);
      assert.ok(
        Math.max(...sectionCounts.values()) - Math.min(...sectionCounts.values()) <= 1,
      );
      assert.ok(
        Math.max(...difficultyCounts.values()) - Math.min(...difficultyCounts.values()) <= 1,
      );
    }

    const generalOnly = {
      categories: [...GENERAL_CATEGORIES],
      imageTopics: [] as (typeof IMAGE_TOPICS)[number][],
      mapTopics: [] as (typeof MAP_TOPICS)[number][],
      count: 10,
      minDifficulty: 1,
      maxDifficulty: MAX_DIFFICULTY,
    };
    for (let seed = 1; seed <= 20; seed++) {
      const round = dealRound(questions, generalOnly, rng(seed));
      const uniqueBuckets = new Set(round.map((question) => bucketKey(question)));
      const difficultyCounts = countBy(round, (question) => String(question.difficulty));
      assert.ok(uniqueBuckets.size >= 8, `general seed ${seed} only ${uniqueBuckets.size} subjects`);
      assert.equal(difficultyCounts.size, 5);
    }

    const tiny = [card("a"), card("b"), card("c")];
    const wrapped = dealRound(
      tiny,
      {
        categories: ["Miscellaneous"],
        imageTopics: [],
        mapTopics: [],
        count: 5,
        minDifficulty: 1,
        maxDifficulty: MAX_DIFFICULTY,
      },
      rng(3),
    );
    assert.equal(new Set(wrapped.slice(0, 3).map((question) => question.id)).size, 3);
    assert.equal(wrapped.length, 5);
  });
});

function countBy<T>(items: readonly T[], key: (item: T) => string): Map<string, number> {
  const counts = new Map<string, number>();
  for (const item of items) {
    const name = key(item);
    counts.set(name, (counts.get(name) ?? 0) + 1);
  }
  return counts;
}

function card(id: string, subtype?: string): Question {
  return {
    id,
    category: "Miscellaneous",
    difficulty: 4,
    prompt: `${id}?`,
    answers: ["x"],
    choices: ["x", "y", "z", "w"],
    kind: "text",
    subtype,
  };
}

function rng(seed: number): () => number {
  let state = seed >>> 0;
  return () => {
    state = (Math.imul(1664525, state) + 1013904223) >>> 0;
    return state / 4294967296;
  };
}
