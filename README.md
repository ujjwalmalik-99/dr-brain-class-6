# Dr Brain School, class 6

The words that the children of class 6 learn in the game: 943 English words, each with one plain meaning.

## Change words

Open `words.txt`. One line is one word:

    door | दरवाज़ा | thing

1. the English word
2. one meaning, in the Hindi that people really speak (Hindi and Urdu mixed, always in Hindi letters)
3. the kind: `thing`, `idea`, `doing`, `how`, `small`, `number`, `time` or `colour`

- Change a meaning: write the new one and save.
- New words: write them **at the end** of the file. The child learns from the top to the bottom, so nobody loses his place.
- Remove a word: better put another word into its line.

`near.txt` holds words that mean nearly the same. They are never offered side by side as answers. Add a line there when two words of a question could both be right.

## What happens then

GitHub checks every change and makes the questions and their wrong answers by itself (`tools/build.py`). When something is not right, the page **Actions** says in which line, and the app keeps the last good state. Otherwise the app has the new words a few minutes later. No new app is needed.

## How the game uses them

Five levels teach new words, the next five levels ask them. What was wrong comes again in the next test level, and what is wrong in the last one comes in the next round.

## Rules

- Half of the new words of the class below are here again, the rest is new.
- No names of children or schools, no keys or passwords: everybody can read this page.
