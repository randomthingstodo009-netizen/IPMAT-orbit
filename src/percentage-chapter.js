/* Authored, data-only pilot chapter. Content is rendered as text, never HTML. */
window.ORBIT_PERCENTAGE_CHAPTER = {
  "id": "percentages",
  "title": "Percentages",
  "eyebrow": "IPMAT ORBIT · QUANTITATIVE ABILITY",
  "lessons": [
    {
      "id": "intro",
      "title": "Introduction to Percentages",
      "subtitle": "A percentage is a way to describe a part out of one hundred.",
      "minutes": 8,
      "goals": [
        "Read a percent as “per hundred”.",
        "Find a percentage of a quantity.",
        "Express one quantity as a percentage of another."
      ],
      "explain": [
        {
          "heading": "Start with one hundred",
          "body": "The word percent means “per hundred”. If 35 out of 100 students choose cricket, then 35% choose cricket. The symbol % is shorthand for ÷ 100."
        },
        {
          "heading": "Why multiplication works",
          "body": "35% means 35/100. “35% of 240” therefore means 35/100 × 240. “Of” means multiply. The fraction 35/100 tells us to take 35 equal hundredths of the whole."
        },
        {
          "heading": "Percentages need a base",
          "body": "A percentage always compares a part with a whole. If 24 is the part and 80 is the whole, the comparison is 24/80 = 30%. Always ask: “percent of what?”"
        }
      ],
      "rules": [
        "x% = x/100",
        "x% of N = (x/100) × N",
        "A as a percentage of B = (A/B) × 100%",
        "10% of a number is one tenth; 1% is one hundredth."
      ],
      "examples": [
        {
          "level": "Beginner",
          "title": "Find 20% of 450",
          "prompt": "A jacket costs ₹450. Find 20% of its price.",
          "steps": [
            "20% means 20/100, which simplifies to 1/5.",
            "“Of” means multiply: 1/5 × 450.",
            "450 ÷ 5 = 90.",
            "So 20% of ₹450 is ₹90."
          ],
          "alternate": "10% of 450 is 45. Since 20% is twice 10%, double 45 to get 90.",
          "shortcut": "For 20%, divide by 5."
        },
        {
          "level": "Intermediate",
          "title": "Find 35% of 80",
          "prompt": "A class has 80 learners. 35% attend a workshop. How many attend?",
          "steps": [
            "10% of 80 is 8, so 30% is 3 × 8 = 24.",
            "5% is half of 10%, so 5% is 4.",
            "35% = 30% + 5%.",
            "24 + 4 = 28 learners."
          ],
          "alternate": "35/100 × 80 = 28.",
          "shortcut": "Split an awkward percentage into friendly pieces: 35% = 30% + 5%."
        },
        {
          "level": "Advanced",
          "title": "A is what percentage of B?",
          "prompt": "A store sells 72 notebooks from a stock of 240. What percentage of the stock was sold?",
          "steps": [
            "Identify the part: 72 notebooks were sold.",
            "Identify the whole: 240 notebooks were stocked.",
            "Part ÷ whole = 72/240 = 3/10.",
            "Convert to percent: 3/10 × 100% = 30%."
          ],
          "alternate": "Cancel 72/240 by dividing both by 24: 3/10.",
          "shortcut": "Write “part over whole” before calculating. Reversing them changes the answer."
        }
      ],
      "traps": [
        "“35% of 80” is not 35 + 80; “of” means multiply.",
        "When asked what percent A is of B, B is the denominator because B is the whole."
      ],
      "film": [
        {
          "title": "One whole",
          "line": "Think of the whole as one hundred equal pieces.",
          "visual": "grid",
          "value": 0,
          "ratio": "0 / 100"
        },
        {
          "title": "Shade the part",
          "line": "Thirty-five shaded squares out of one hundred are 35%.",
          "visual": "grid",
          "value": 35,
          "ratio": "35 / 100 = 35%"
        },
        {
          "title": "Find a part of a number",
          "line": "20% of 450 means 20 hundredths of 450.",
          "visual": "bar",
          "value": 20,
          "ratio": "20/100 × 450"
        },
        {
          "title": "Use friendly chunks",
          "line": "10% is 45, so 20% is 90.",
          "visual": "bar",
          "value": 20,
          "ratio": "45 + 45 = 90"
        },
        {
          "title": "Compare part to whole",
          "line": "72 out of 240 is 3/10, or 30%.",
          "visual": "bar",
          "value": 30,
          "ratio": "72 ÷ 240 × 100"
        }
      ],
      "narration": "A percentage means a number of parts out of one hundred. The symbol is a shortcut for dividing by one hundred. So thirty-five percent is thirty-five hundredths, or thirty-five over one hundred. When we ask for thirty-five percent of eighty, the word of tells us to multiply: thirty-five over one hundred times eighty. We can also split it into thirty percent and five percent. Ten percent of eighty is eight, so thirty percent is twenty-four and five percent is four. Add them to get twenty-eight. When you are asked what percentage one amount is of another, place the part over the whole, then multiply by one hundred. Always identify the whole first; it is the base of the comparison."
    },
    {
      "id": "conversions",
      "title": "Fraction, Decimal and Percentage Conversion",
      "subtitle": "Move between three ways of writing the same part.",
      "minutes": 9,
      "goals": [
        "Convert a fraction to a percent.",
        "Convert a decimal to a percent and back.",
        "Choose a convenient form for mental arithmetic."
      ],
      "explain": [
        {
          "heading": "Fraction to percentage",
          "body": "A fraction a/b says “a parts out of b”. To compare it with “out of one hundred”, multiply by 100%. Example: 3/4 × 100% = 75%."
        },
        {
          "heading": "Decimal to percentage",
          "body": "A decimal is already a fraction with a power of ten underneath. Multiplying by 100 shifts the decimal point two places right: 0.42 = 42%. Going from percent to decimal reverses that: divide by 100."
        },
        {
          "heading": "Equivalent forms",
          "body": "1/2 = 0.5 = 50%. These are not three different amounts; they are three notations for the same part of a whole."
        }
      ],
      "rules": [
        "Fraction → percent: (numerator ÷ denominator) × 100%",
        "Decimal → percent: multiply by 100",
        "Percent → decimal: divide by 100",
        "Percent → fraction: write over 100 and simplify."
      ],
      "examples": [
        {
          "level": "Beginner",
          "title": "Convert 3/5 to a percentage",
          "prompt": "Write 3/5 as a percentage.",
          "steps": [
            "Divide 3 by 5: 3 ÷ 5 = 0.6.",
            "Multiply the decimal by 100 to express it per hundred.",
            "0.6 × 100% = 60%.",
            "Therefore 3/5 = 60%."
          ],
          "alternate": "Make the denominator 100: 3/5 = 60/100 = 60%.",
          "shortcut": "If the denominator can become 100 easily, scale the fraction instead of using long division."
        },
        {
          "level": "Intermediate",
          "title": "Convert 0.375 to a fraction and percent",
          "prompt": "Write 0.375 as both a fraction in simplest form and a percentage.",
          "steps": [
            "Three decimal places means 0.375 = 375/1000.",
            "Simplify by dividing numerator and denominator by 125: 375/1000 = 3/8.",
            "For a percentage, move the decimal two places right: 0.375 × 100% = 37.5%.",
            "So 0.375 = 3/8 = 37.5%."
          ],
          "alternate": "3/8 × 100% = 300/8% = 37.5%.",
          "shortcut": "Memorise common anchors: 1/8 = 12.5%, so 3/8 = 37.5%."
        },
        {
          "level": "Advanced",
          "title": "Convert 7/16 without a calculator",
          "prompt": "Express 7/16 as a percentage.",
          "steps": [
            "Make the denominator 100: 7/16 × 100 = 700/16.",
            "Divide 700 by 16: 16 × 43 = 688, remainder 12.",
            "12/16 = 0.75, so 700/16 = 43.75.",
            "Therefore 7/16 = 43.75%."
          ],
          "alternate": "1/16 = 6.25%, so 7/16 = 7 × 6.25% = 43.75%.",
          "shortcut": "Use 1/16 = 6.25% for quick conversion."
        }
      ],
      "traps": [
        "When converting decimal to percent, move the decimal right twice; moving left gives a value 100 times too small.",
        "A percentage is not automatically a whole number: 0.375 is 37.5%, not 375%."
      ],
      "film": [
        {
          "title": "One quantity, three outfits",
          "line": "Three-fifths, 0.6 and 60% all mean the same share.",
          "visual": "grid",
          "value": 60,
          "ratio": "3/5 = 0.6 = 60%"
        },
        {
          "title": "Fraction to hundredths",
          "line": "Multiply by 100 to compare with one hundred.",
          "visual": "bar",
          "value": 75,
          "ratio": "3/4 × 100 = 75%"
        },
        {
          "title": "Decimal point moves",
          "line": "0.42 becomes 42% when we multiply by 100.",
          "visual": "bar",
          "value": 42,
          "ratio": "0.42 × 100 = 42%"
        },
        {
          "title": "Simplify first",
          "line": "375/1000 reduces to 3/8.",
          "visual": "fraction",
          "value": 37.5,
          "ratio": "375/1000 = 3/8"
        },
        {
          "title": "Check the scale",
          "line": "Percent is always “out of one hundred”.",
          "visual": "grid",
          "value": 37.5,
          "ratio": "3/8 = 37.5%"
        }
      ],
      "narration": "A fraction, a decimal and a percentage can describe the same part. A fraction such as three-fifths means three parts out of five. To express it out of one hundred, divide three by five to get zero point six, then multiply by one hundred: sixty percent. To convert a decimal to a percentage, multiply by one hundred, which moves the decimal point two places right. To go back, divide by one hundred. For example, zero point three seven five is thirty-seven point five percent. As a fraction, it is three hundred seventy-five over one thousand; divide top and bottom by one hundred twenty-five to get three-eighths. Always check the scale: a quantity smaller than one should normally become a percent between zero and one hundred."
    },
    {
      "id": "increase-decrease",
      "title": "Percentage Increase and Decrease",
      "subtitle": "Measure the change against the original amount.",
      "minutes": 10,
      "goals": [
        "Find the amount of an increase or decrease.",
        "Calculate the new value with a multiplier.",
        "Compute percentage change from two values."
      ],
      "explain": [
        {
          "heading": "Change is measured from the start",
          "body": "If a price rises from ₹800 to ₹920, the increase is ₹120. The percentage increase is 120/800 × 100 = 15%. The denominator is the original ₹800 because that is the starting base."
        },
        {
          "heading": "Build the new amount",
          "body": "An increase of 15% leaves the original 100% and adds 15%, so the new amount is 115% of the original. A decrease of 15% leaves 85%. This is why multipliers are 1 + r/100 and 1 − r/100."
        },
        {
          "heading": "A multiplier is a scale factor",
          "body": "A 12% increase means multiply by 1.12. The “1” keeps the whole original amount; “0.12” is the added part."
        }
      ],
      "rules": [
        "Increase by r%: new = original × (1 + r/100)",
        "Decrease by r%: new = original × (1 − r/100)",
        "Percentage change = (new − original)/original × 100%",
        "Use the magnitude of the change for a decrease, then label it decrease."
      ],
      "examples": [
        {
          "level": "Beginner",
          "title": "Increase ₹800 by 15%",
          "prompt": "A monthly allowance of ₹800 rises by 15%. Find the new allowance.",
          "steps": [
            "15% of 800 = 0.15 × 800 = 120.",
            "Add the increase to the original: 800 + 120 = 920.",
            "The new allowance is ₹920."
          ],
          "alternate": "Multiply directly: 800 × 1.15 = 920.",
          "shortcut": "For a rise, the multiplier is greater than 1."
        },
        {
          "level": "Intermediate",
          "title": "Find the percentage decrease",
          "prompt": "A price falls from ₹1,250 to ₹1,000. What is the percentage decrease?",
          "steps": [
            "Decrease = 1,250 − 1,000 = ₹250.",
            "Use the original price as the base: 250/1,250 × 100%.",
            "250/1,250 = 1/5 = 20%.",
            "The price decreased by 20%."
          ],
          "alternate": "1,000 is 80% of 1,250, so the fall is 100% − 80% = 20%.",
          "shortcut": "Compare the final value to the original only after identifying which is the base."
        },
        {
          "level": "Advanced",
          "title": "Undo one increase after another",
          "prompt": "A value is increased by 20%, then increased by 10%. Find the overall percentage increase.",
          "steps": [
            "Start with a convenient 100.",
            "After +20%, it becomes 120.",
            "A 10% increase is now 10% of 120, which is 12.",
            "Final value = 132, so the total increase from 100 is 32%."
          ],
          "alternate": "Use multipliers: 1.20 × 1.10 = 1.32.",
          "shortcut": "Each percentage change applies to the amount present at that step."
        }
      ],
      "traps": [
        "Do not divide a change by the final amount when asked for percentage change; the base is normally the original amount.",
        "A 15% increase means 115% of the original, not 15% of it."
      ],
      "film": [
        {
          "title": "Mark the starting point",
          "line": "The original amount is the 100% base.",
          "visual": "bar",
          "value": 100,
          "ratio": "₹800 = 100%"
        },
        {
          "title": "Find the added part",
          "line": "15% of ₹800 is ₹120.",
          "visual": "bar",
          "value": 15,
          "ratio": "0.15 × 800 = 120"
        },
        {
          "title": "Add, do not replace",
          "line": "The new total is the original plus its increase.",
          "visual": "bar",
          "value": 115,
          "ratio": "800 + 120 = 920"
        },
        {
          "title": "Turn it into one step",
          "line": "A 15% rise is multiplication by 1.15.",
          "visual": "bar",
          "value": 115,
          "ratio": "800 × 1.15 = 920"
        },
        {
          "title": "Check against the base",
          "line": "The ₹250 fall is 20% of ₹1,250.",
          "visual": "bar",
          "value": 80,
          "ratio": "100% − 20% = 80%"
        }
      ],
      "narration": "A percentage increase or decrease is always measured against the original amount. Suppose eight hundred rupees rises by fifteen percent. The increase is fifteen hundredths times eight hundred, which is one hundred twenty rupees. Add it to the original: the new amount is nine hundred twenty. There is a faster multiplier method: after a fifteen percent rise, the full new amount is one hundred fifteen percent of the old one, so multiply by one point one five. For a decrease of twenty percent, keep eighty percent, so multiply by zero point eight. If a price falls from twelve hundred fifty to one thousand, the fall is two hundred fifty. Divide that change by the original twelve hundred fifty: one fifth, or twenty percent. Do not divide by the final price. The starting amount is the base."
    },
    {
      "id": "successive",
      "title": "Successive Percentage Change",
      "subtitle": "When changes happen one after another, the base changes too.",
      "minutes": 10,
      "goals": [
        "Apply changes in order using multipliers.",
        "Find a net percentage change.",
        "Recognise when increases and decreases do not cancel."
      ],
      "explain": [
        {
          "heading": "Why the base changes",
          "body": "After a 20% rise, the amount is 120% of its original value. A later 10% fall is taken from this new amount, not from the old starting amount."
        },
        {
          "heading": "Multiply the scale factors",
          "body": "Convert each change into a multiplier and multiply them in order. For +20% then −10%, use 1.20 × 0.90 = 1.08. The final amount is 108% of the start, a net increase of 8%."
        },
        {
          "heading": "Equal rise and fall",
          "body": "A 10% rise followed by a 10% fall gives 1.10 × 0.90 = 0.99. The result is 99% of the start: a 1% decrease, not zero change."
        }
      ],
      "rules": [
        "Successive changes: final = original × m₁ × m₂ × …",
        "For +a% then −b%, net change = a − b − ab/100 percent.",
        "For two increases a% and b%, net increase = a + b + ab/100 percent.",
        "A net multiplier above 1 is an increase; below 1 is a decrease."
      ],
      "examples": [
        {
          "level": "Beginner",
          "title": "A 25% rise then a 20% fall",
          "prompt": "A price of ₹1,000 rises by 25%, then falls by 20%. Find the final price.",
          "steps": [
            "After the rise: 1,000 × 1.25 = ₹1,250.",
            "The fall is 20% of ₹1,250: 0.20 × 1,250 = ₹250.",
            "Subtract: 1,250 − 250 = ₹1,000.",
            "The two changes cancel in this particular case."
          ],
          "alternate": "1.25 × 0.80 = 1.00, so the final value equals the start.",
          "shortcut": "Check whether the second multiplier exactly reverses the first: 1.25 is reversed by 0.80."
        },
        {
          "level": "Intermediate",
          "title": "Equal percentage up and down",
          "prompt": "A number increases by 10% and then decreases by 10%. Find the net change.",
          "steps": [
            "Take 100 as the starting number.",
            "After a 10% increase: 100 × 1.10 = 110.",
            "A 10% decrease is now 10% of 110 = 11.",
            "Final number = 110 − 11 = 99.",
            "It is 1 less than 100, so the net change is a 1% decrease."
          ],
          "alternate": "1.10 × 0.90 = 0.99.",
          "shortcut": "Equal successive rise and fall of r% causes a loss of r²/100%. Here 10²/100 = 1%."
        },
        {
          "level": "Advanced",
          "title": "Combine +20% and −10%",
          "prompt": "An index rises 20% and then falls 10%. Find the overall percentage change.",
          "steps": [
            "The rise multiplier is 1.20.",
            "The fall multiplier is 0.90.",
            "Combined multiplier = 1.20 × 0.90 = 1.08.",
            "1.08 means 108% of the original.",
            "Overall change = 8% increase."
          ],
          "alternate": "Use a − b − ab/100 = 20 − 10 − 2 = 8%.",
          "shortcut": "For one rise and one fall, the product term is subtracted."
        }
      ],
      "traps": [
        "Adding +20% and −10% to get +10% ignores that the second change acts on a new base.",
        "Equal percentage rise and fall do not cancel; the fall is taken from the larger amount."
      ],
      "film": [
        {
          "title": "First change",
          "line": "A 20% rise turns 100 into 120.",
          "visual": "bar",
          "value": 120,
          "ratio": "100 × 1.20 = 120"
        },
        {
          "title": "New base",
          "line": "The next change is calculated from 120.",
          "visual": "bar",
          "value": 20,
          "ratio": "10% of 120 = 12"
        },
        {
          "title": "Multiply the factors",
          "line": "The sequence is one point two times zero point nine.",
          "visual": "equation",
          "value": 108,
          "ratio": "1.20 × 0.90 = 1.08"
        },
        {
          "title": "Equal is not opposite",
          "line": "110 falls by 11, not by the original 10.",
          "visual": "bar",
          "value": 99,
          "ratio": "100 → 110 → 99"
        },
        {
          "title": "Net result",
          "line": "A multiplier of 0.99 means a 1% fall.",
          "visual": "bar",
          "value": 99,
          "ratio": "99% of the start"
        }
      ],
      "narration": "For successive percentage changes, the base can change after every step. A twenty percent increase multiplies the starting amount by one point two. A ten percent decrease multiplies the new amount by zero point nine. Together, one point two times zero point nine equals one point zero eight, so the overall result is an eight percent increase. Here is a useful warning: a ten percent rise followed by a ten percent fall does not return to the start. Start with one hundred. The rise gives one hundred ten. Ten percent of one hundred ten is eleven, so the final amount is ninety-nine. That is a one percent decrease. Always multiply the change factors, or carry each new amount forward. Never simply add percentages from different steps."
    },
    {
      "id": "comparison",
      "title": "Percentage Comparison",
      "subtitle": "“More than” and “less than” depend on which quantity is the base.",
      "minutes": 9,
      "goals": [
        "Compare two quantities using a clear base.",
        "Reverse a percentage comparison.",
        "Distinguish percentage points from percent change."
      ],
      "explain": [
        {
          "heading": "Choose who is the base",
          "body": "If A is 25% more than B, then B is the base. Let B = 100. A = 125. The difference is 25, which is 25% of B."
        },
        {
          "heading": "Reverse comparisons are asymmetric",
          "body": "In that same example, B is 25/125 = 20% less than A. The difference is still 25, but it is now compared with 125."
        },
        {
          "heading": "Percent versus percentage points",
          "body": "A rate moving from 30% to 45% rises by 15 percentage points. Relative to the original 30%, that is a 15/30 × 100 = 50% increase."
        }
      ],
      "rules": [
        "A is r% more than B ⇒ A = B(1 + r/100).",
        "If A is r% more than B, B is [r/(100+r)] × 100% less than A.",
        "Percent change uses a base; percentage-point change is direct subtraction of rates."
      ],
      "examples": [
        {
          "level": "Beginner",
          "title": "Compare 1,200 and 1,000",
          "prompt": "By what percentage is 1,200 greater than 1,000?",
          "steps": [
            "Difference = 1,200 − 1,000 = 200.",
            "The wording “greater than 1,000” makes 1,000 the base.",
            "200/1,000 × 100% = 20%.",
            "So 1,200 is 20% greater than 1,000."
          ],
          "alternate": "1,200 is 120% of 1,000, so it is 20% more.",
          "shortcut": "Underline the amount after “than”; it is usually the comparison base."
        },
        {
          "level": "Intermediate",
          "title": "Reverse the comparison",
          "prompt": "A is 40% more than B. By what percentage is B less than A?",
          "steps": [
            "Let B = 100. Then A = 140.",
            "The difference is 40.",
            "Now compare the difference with A: 40/140 × 100%.",
            "40/140 = 2/7, so the answer is 28 4/7% approximately.",
            "Therefore B is about 28.57% less than A."
          ],
          "alternate": "Reverse formula: 40/(100+40) × 100% = 28.57%.",
          "shortcut": "A 40% increase reverses to a decrease of 40/140, not 40%."
        },
        {
          "level": "Advanced",
          "title": "Rates and percentage points",
          "prompt": "A tax rate changes from 30% to 45%. Find the increase in percentage points and the relative percentage increase.",
          "steps": [
            "Percentage-point increase = 45 − 30 = 15 points.",
            "Relative increase compares the change 15 with the original rate 30.",
            "15/30 × 100% = 50%.",
            "So the rate rose by 15 percentage points, which is a 50% relative increase."
          ],
          "alternate": "Use the two requested bases separately: direct difference for points; change/original for percent.",
          "shortcut": "State the unit: percentage points or percent. They answer different questions."
        }
      ],
      "traps": [
        "“A is 25% more than B” does not mean “B is 25% less than A”; the denominator changes.",
        "A rise from 30% to 45% is 15 percentage points, but a 50% relative increase."
      ],
      "film": [
        {
          "title": "Name the base",
          "line": "“A is more than B” uses B as the base.",
          "visual": "bar",
          "value": 100,
          "ratio": "B = 100"
        },
        {
          "title": "Build A",
          "line": "If A is 25% more, A becomes 125.",
          "visual": "bar",
          "value": 125,
          "ratio": "A = 125"
        },
        {
          "title": "Reverse carefully",
          "line": "The same gap is 20% of 125.",
          "visual": "bar",
          "value": 20,
          "ratio": "25 ÷ 125 = 20%"
        },
        {
          "title": "Compare rates",
          "line": "30% to 45% is 15 percentage points.",
          "visual": "bar",
          "value": 45,
          "ratio": "45% − 30% = 15 points"
        },
        {
          "title": "Relative change",
          "line": "That 15-point gain is half of the original 30%.",
          "visual": "bar",
          "value": 50,
          "ratio": "15 ÷ 30 = 50%"
        }
      ],
      "narration": "Percentage comparisons depend on the base. If A is twenty-five percent more than B, choose a convenient value for B, such as one hundred. Then A is one hundred twenty-five. Now reverse the comparison: the gap is twenty-five, but it is measured against A, which is one hundred twenty-five. Twenty-five divided by one hundred twenty-five is twenty percent. So B is twenty percent less than A, not twenty-five percent less. Rates also need careful wording. A rate rising from thirty percent to forty-five percent increases by fifteen percentage points. Its relative percentage increase is fifteen divided by thirty, or fifty percent. Ask what the question wants before choosing the denominator."
    },
    {
      "id": "growth",
      "title": "Population and Growth-Based Questions",
      "subtitle": "Repeated growth or decline is a chain of multipliers.",
      "minutes": 10,
      "goals": [
        "Model repeated annual growth.",
        "Model repeated decline.",
        "Use the number of time periods correctly."
      ],
      "explain": [
        {
          "heading": "One period at a time",
          "body": "If a population grows by 5%, each year it becomes 105% of its value at the start of that year. After two years, multiply by 1.05 twice."
        },
        {
          "heading": "Why the power appears",
          "body": "P × 1.05 × 1.05 = P × 1.05². For n equal periods, the multiplier repeats n times, so final population = P(1+r/100)^n."
        },
        {
          "heading": "Decline uses a remaining fraction",
          "body": "A 10% decline leaves 90%, so use 0.90 each period. Do not subtract 10% of the starting population repeatedly unless the question says the decline is a fixed number."
        }
      ],
      "rules": [
        "Growth: final = P(1 + r/100)^n",
        "Decline: final = P(1 − r/100)^n",
        "n counts completed growth periods, not calendar labels.",
        "For varying rates, multiply one factor per period."
      ],
      "examples": [
        {
          "level": "Beginner",
          "title": "5% growth for two years",
          "prompt": "A town has 20,000 residents and grows 5% each year. Find its population after two years.",
          "steps": [
            "After year 1: 20,000 × 1.05 = 21,000.",
            "Year 2 growth is 5% of 21,000 = 1,050.",
            "After year 2: 21,000 + 1,050 = 22,050.",
            "Population = 22,050."
          ],
          "alternate": "20,000 × 1.05² = 20,000 × 1.1025 = 22,050.",
          "shortcut": "For small n, calculate each year explicitly to avoid exponent mistakes."
        },
        {
          "level": "Intermediate",
          "title": "Repeated population decline",
          "prompt": "A village has 50,000 people. Its population falls 10% each year for two years. Find the final population.",
          "steps": [
            "A 10% fall leaves 90%, so the multiplier is 0.90.",
            "After year 1: 50,000 × 0.90 = 45,000.",
            "After year 2: 45,000 × 0.90 = 40,500.",
            "Final population = 40,500."
          ],
          "alternate": "50,000 × 0.9² = 50,000 × 0.81 = 40,500.",
          "shortcut": "A repeated decline compounds; the second 10% is taken from 45,000."
        },
        {
          "level": "Advanced",
          "title": "Growth then decline",
          "prompt": "A population grows 20% in one year and falls 10% the next. What is the net change?",
          "steps": [
            "Use factors 1.20 and 0.90.",
            "Combined factor = 1.20 × 0.90 = 1.08.",
            "The final amount is 108% of the original.",
            "Net change is an 8% increase."
          ],
          "alternate": "Assume 100 people: 100 → 120 → 108.",
          "shortcut": "When the rates differ, do not use a same-rate shortcut; multiply the factors."
        }
      ],
      "traps": [
        "A 5% growth for two years is not 10% of the initial amount; year 2 starts from the year-1 population.",
        "If the question says a fixed number leaves each year, that is not percentage compounding."
      ],
      "film": [
        {
          "title": "Starting population",
          "line": "The starting population is the first 100%.",
          "visual": "bar",
          "value": 100,
          "ratio": "P = 20,000"
        },
        {
          "title": "Year one",
          "line": "5% growth means multiply by 1.05.",
          "visual": "bar",
          "value": 105,
          "ratio": "20,000 × 1.05"
        },
        {
          "title": "Year two",
          "line": "Apply 5% to the new population.",
          "visual": "bar",
          "value": 110.25,
          "ratio": "21,000 × 1.05"
        },
        {
          "title": "Repeated factor",
          "line": "Two identical years create a square.",
          "visual": "equation",
          "value": 110.25,
          "ratio": "P × 1.05²"
        },
        {
          "title": "Decline case",
          "line": "A 10% fall leaves 90% each year.",
          "visual": "bar",
          "value": 81,
          "ratio": "0.90² = 0.81"
        }
      ],
      "narration": "Growth over several years is compound growth because each year begins from the population reached in the previous year. If a town has twenty thousand residents and grows five percent annually, multiply by one point zero five for each year. After the first year there are twenty-one thousand. Five percent of that is one thousand fifty, so the second-year total is twenty-two thousand fifty. In one expression, twenty thousand times one point zero five squared gives the same result. A ten percent decline leaves ninety percent, so use zero point nine each year. Two years gives zero point nine squared, or eighty-one percent of the original. Count the completed time periods carefully, and use a separate multiplier whenever the annual rate changes."
    },
    {
      "id": "reverse",
      "title": "Reverse Percentage",
      "subtitle": "Work backwards by undoing the multiplier, not by subtracting the same rate.",
      "minutes": 10,
      "goals": [
        "Recover an original value from a final value.",
        "Reverse increases and discounts.",
        "Explain why the forward percentage is not the reverse percentage."
      ],
      "explain": [
        {
          "heading": "The final is a fraction of the original",
          "body": "After a 20% discount, a product costs 80% of its original price. If that final price is ₹800, then ₹800 = 0.8 × original price."
        },
        {
          "heading": "Undo multiplication with division",
          "body": "To find the original, divide the final value by the multiplier: 800 ÷ 0.8 = 1,000. Adding 20% of 800 would be wrong because the discount was 20% of the original 1,000."
        },
        {
          "heading": "Increase reversed",
          "body": "After a 15% increase, the final value is 115% of the original. Divide the final value by 1.15 to recover the start."
        }
      ],
      "rules": [
        "Original before r% increase = final ÷ (1 + r/100)",
        "Original before r% decrease = final ÷ (1 − r/100)",
        "Reverse by dividing by the forward multiplier.",
        "Do not apply the same percentage to the final amount unless the bases are equal."
      ],
      "examples": [
        {
          "level": "Beginner",
          "title": "Undo a 20% discount",
          "prompt": "After a 20% discount, a bag sells for ₹800. Find its original price.",
          "steps": [
            "A 20% discount leaves 80% of the original.",
            "Let original price be x: 0.80x = 800.",
            "Divide both sides by 0.80: x = 800/0.80 = 1,000.",
            "Original price = ₹1,000."
          ],
          "alternate": "₹800 is four-fifths of the original, so original = 800 × 5/4 = ₹1,000.",
          "shortcut": "Discounted price ÷ (1 − discount rate)."
        },
        {
          "level": "Intermediate",
          "title": "Recover salary before an increase",
          "prompt": "A salary after a 15% raise is ₹23,000. What was it before the raise?",
          "steps": [
            "After a 15% raise, the salary is 115% of its old value.",
            "Write 1.15x = 23,000.",
            "x = 23,000/1.15 = 20,000.",
            "The original salary was ₹20,000."
          ],
          "alternate": "23,000 ÷ 115 × 100 = 20,000.",
          "shortcut": "If the final is 115%, divide by 1.15; do not subtract 15% of 23,000."
        },
        {
          "level": "Advanced",
          "title": "Reverse two changes",
          "prompt": "A value is increased by 25%, then discounted by 20%. The final value is ₹1,000. Find the starting value.",
          "steps": [
            "The increase factor is 1.25 and the discount factor is 0.80.",
            "Combined factor = 1.25 × 0.80 = 1.00.",
            "Final equals the starting amount.",
            "Therefore the starting value is ₹1,000."
          ],
          "alternate": "Undo in reverse order: 1,000 ÷ 0.80 = 1,250; then 1,250 ÷ 1.25 = 1,000.",
          "shortcut": "To reverse a chain, divide by the combined factor or undo each factor in reverse order."
        }
      ],
      "traps": [
        "Adding 20% to ₹800 gives ₹960, not the original price; ₹800 is 80% of the original.",
        "Reverse an increase by division too: subtracting the same percentage from the final uses the wrong base."
      ],
      "film": [
        {
          "title": "Final price",
          "line": "₹800 is what remains after a discount.",
          "visual": "bar",
          "value": 80,
          "ratio": "₹800 = 80%"
        },
        {
          "title": "Name the multiplier",
          "line": "A 20% discount leaves a factor of 0.80.",
          "visual": "equation",
          "value": 80,
          "ratio": "0.80 × original = 800"
        },
        {
          "title": "Undo the scale",
          "line": "Divide the final value by 0.80.",
          "visual": "equation",
          "value": 100,
          "ratio": "800 ÷ 0.80 = 1,000"
        },
        {
          "title": "Increase case",
          "line": "A 15% raise means the final is 115%.",
          "visual": "bar",
          "value": 115,
          "ratio": "23,000 ÷ 1.15"
        },
        {
          "title": "Reverse a chain",
          "line": "Undo each multiplier in reverse order.",
          "visual": "equation",
          "value": 100,
          "ratio": "÷ 0.80 then ÷ 1.25"
        }
      ],
      "narration": "Reverse percentage problems give you the final amount and ask for the starting amount. If a bag sells for eight hundred rupees after a twenty percent discount, the eight hundred is not one hundred percent. The discount leaves eighty percent. So eighty hundredths times the original equals eight hundred. Divide by zero point eight to get one thousand rupees. Do not add twenty percent of eight hundred; the discount was calculated from the original thousand. The same reasoning works for increases. A salary after a fifteen percent raise is one hundred fifteen percent of its old value, so divide the final salary by one point one five. To reverse several changes, divide by their combined multiplier, or undo them one at a time in reverse order."
    },
    {
      "id": "profit-loss",
      "title": "Applications of Percentages in Profit, Loss and Discounts",
      "subtitle": "Profit uses cost price; discount uses marked price.",
      "minutes": 12,
      "goals": [
        "Calculate profit and loss percentages using cost price.",
        "Calculate discount using marked price.",
        "Combine markup and discount factors to find final profit or loss."
      ],
      "explain": [
        {
          "heading": "Cost price is the profit base",
          "body": "Profit = selling price − cost price. Profit percent = profit/cost price × 100. If an item costs ₹500 and sells for ₹600, profit is ₹100, or 20% of cost."
        },
        {
          "heading": "Marked price is the discount base",
          "body": "Discount percent = discount/marked price × 100. A 20% discount on a marked price of ₹800 is ₹160, so the selling price is ₹640."
        },
        {
          "heading": "Combine the chain",
          "body": "If cost is C, markup is m%, and discount is d%, then selling price = C(1+m/100)(1−d/100). Compare the result with C to find profit or loss."
        }
      ],
      "rules": [
        "Profit% = (SP−CP)/CP × 100",
        "Loss% = (CP−SP)/CP × 100",
        "Discount% = (MP−SP)/MP × 100",
        "SP after markup m% and discount d% = CP(1+m/100)(1−d/100)."
      ],
      "examples": [
        {
          "level": "Beginner",
          "title": "Find profit percentage",
          "prompt": "An item costs ₹500 and sells for ₹600. Find the profit and profit percentage.",
          "steps": [
            "Profit = SP − CP = 600 − 500 = ₹100.",
            "Profit percent uses cost price: 100/500 × 100%.",
            "100/500 = 1/5 = 20%.",
            "Profit = ₹100, or 20%."
          ],
          "alternate": "₹100 is one-fifth of ₹500, so profit is 20%.",
          "shortcut": "Profit/loss percentage is always based on cost price."
        },
        {
          "level": "Intermediate",
          "title": "Marked price with discount",
          "prompt": "A shop marks an item at ₹800 and offers a 20% discount. Find the selling price.",
          "steps": [
            "Discount = 20% of marked price = 0.20 × 800 = ₹160.",
            "Selling price = marked price − discount.",
            "800 − 160 = ₹640.",
            "Selling price is ₹640."
          ],
          "alternate": "After 20% off, 80% remains: 800 × 0.80 = 640.",
          "shortcut": "Use remaining percentage directly when only the sale price is needed."
        },
        {
          "level": "Advanced",
          "title": "Markup, discount and profit",
          "prompt": "An item costs ₹500. It is marked 60% above cost and then discounted by 25%. Find the profit percentage.",
          "steps": [
            "Marked price = 500 × 1.60 = ₹800.",
            "After 25% discount, selling price = 800 × 0.75 = ₹600.",
            "Profit = 600 − 500 = ₹100.",
            "Profit percentage = 100/500 × 100% = 20%."
          ],
          "alternate": "Combined factor = 1.60 × 0.75 = 1.20, so selling price is 120% of cost.",
          "shortcut": "Choose cost price as 100 to make markup and profit comparison quick."
        }
      ],
      "traps": [
        "A discount percentage is based on marked price; profit percentage is based on cost price.",
        "A 60% markup followed by 25% discount is not a 35% profit; multiply the factors."
      ],
      "film": [
        {
          "title": "Start with cost",
          "line": "Cost price is the base for profit or loss.",
          "visual": "bar",
          "value": 100,
          "ratio": "CP = ₹500"
        },
        {
          "title": "Add the markup",
          "line": "60% above cost makes the tag 160% of cost.",
          "visual": "bar",
          "value": 160,
          "ratio": "MP = 500 × 1.60"
        },
        {
          "title": "Take the discount",
          "line": "A 25% discount leaves 75% of the tag.",
          "visual": "bar",
          "value": 120,
          "ratio": "SP = 800 × 0.75"
        },
        {
          "title": "Compare with cost",
          "line": "₹600 selling price is ₹100 above ₹500 cost.",
          "visual": "bar",
          "value": 120,
          "ratio": "Profit = ₹100"
        },
        {
          "title": "Profit rate",
          "line": "₹100 profit is 20% of the ₹500 cost.",
          "visual": "equation",
          "value": 20,
          "ratio": "100 ÷ 500 × 100 = 20%"
        }
      ],
      "narration": "Commercial questions use different bases for different percentages. Profit percentage is calculated from cost price. Discount percentage is calculated from marked price. Suppose an item costs five hundred rupees, is marked sixty percent above cost, then receives a twenty-five percent discount. The marked price is one hundred sixty percent of cost: five hundred times one point six, or eight hundred rupees. The discount leaves seventy-five percent, so the selling price is eight hundred times zero point seven five, or six hundred. The profit is one hundred rupees. Divide that by the five hundred rupee cost to get twenty percent profit. Do not subtract sixty and twenty-five to claim thirty-five percent profit. The markup and discount act in sequence, so multiply their factors."
    }
  ]
};
