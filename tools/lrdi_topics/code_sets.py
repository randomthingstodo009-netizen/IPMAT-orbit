"""Two Coding–Decoding papers, 25 items each.

The papers set these in runs: one cipher is established by an example and then
two or three questions apply it, so each block here is one cipher plus the
questions that hang off it. Number codes and letter-value codes are mixed in, as
the papers do, because a paper that is nothing but alphabet shifts stops testing
whether the candidate can tell which kind of code is in front of them.

Every key is `cipher.encode(...)` or `cipher.decode(...)`, and `check()` refuses
any item whose options are not the right shape.
"""

import re

import code_devices as D
import code_model as C

# ==========================================================================
# blocks
# ==========================================================================
def shift_block():
    cipher = C.shift(3)
    return [
        ('a letter shift, established by one example',
         [D.encode_item(cipher, 'TABLE', 'HOUSE'),
          D.encode_item(cipher, 'PLANT', 'CLOUD'),
          D.decode_to_plain_item(cipher, 'CHAIR')]),
    ]


def positional_block():
    cipher = C.positional(1)
    return [
        ('a code that moves each letter by its own position',
         [D.encode_item(cipher, 'PLANT', 'CLOUD'),
          D.encode_item(cipher, 'GRAPE', 'HONEY'),
          D.encode_item(cipher, 'LEMON', 'MONEY'),
          D.decode_to_plain_item(cipher, 'NIGHT')]),
    ]


def reverse_block():
    cipher = C.reverse_shift(2)
    return [
        ('a code that writes the word backwards, then shifts it',
         [D.encode_item(cipher, 'STONE', 'BRAIN'),
          D.encode_item(cipher, 'OCEAN', 'PIANO'),
          D.encode_item(cipher, 'QUEEN', 'RIVER'),
          D.decode_to_plain_item(cipher, 'SHEEP')]),
    ]


def keyboard_block():
    cipher = C.keyboard('right')
    return [
        ('a keyboard code, one letter to the right',
         [D.encode_item(cipher, 'HOUSE', 'READS'),
          D.encode_item(cipher, 'CROWN', 'STONE'),
          D.encode_item(cipher, 'TIGER', 'DRINK'),
          D.encode_item(cipher, 'WATER', 'VOICE')]),
    ]


def number_block():
    cipher = C.digit_shift(4)
    return [
        ('a digit code',
         [D.digit_item(cipher, '5073', '2918'),
          D.digit_item(cipher, '3164', '6805'),
          D.digit_item(cipher, '9250', '1379')]),
    ]


def letter_value_block():
    return [
        ('letter values',
         [D.letter_value_item('TABLE'),
          D.value_sum_item('TABLE'),
          D.letter_value_item('CHAIR'),
          D.value_sum_item('STONE'),
          D.letter_value_item('GRAPE')]),
    ]


def second_shift_block():
    """A second shift, so the paper cannot be answered by memorising the first."""
    cipher = C.shift(4)
    return [
        ('a second shift, to be worked out on its own',
         [D.encode_item(cipher, 'HOUSE', 'TABLE'),
          D.decode_to_plain_item(cipher, 'HONEY'),
          D.encode_item(cipher, 'BRAIN', 'FIELD')]),
    ]


def digit_block_1():
    cipher = C.digit_shift(3)
    return [
        ('a digit code',
         [D.digit_item(cipher, '4061', '9273'),
          D.digit_item(cipher, '5380', '1642')]),
    ]


def coding_1():
    return (shift_block() + positional_block() + reverse_block() +
            keyboard_block() + second_shift_block() + digit_block_1() +
            letter_value_block())


def positional_block_2():
    """The positional cipher again, with the step doubled.

    A candidate who has learned "move the nth letter by n" from paper one will
    get this wrong unless they read the example, which is the point of asking it.
    """
    cipher = C.positional(2)
    return [
        ('a positional code with a doubled step',
         [D.encode_item(cipher, 'PLANT', 'GRAPE'),
          D.encode_item(cipher, 'LEMON', 'NIGHT'),
          D.decode_to_plain_item(cipher, 'OCEAN'),
          D.encode_item(cipher, 'BRAIN', 'CHAIR')]),
    ]


def shift_block_3():
    cipher = C.shift(6)
    return [
        ('one more shift',
         [D.encode_item(cipher, 'STONE', 'RIVER')]),
    ]


def coding_2():
    return (keyboard_block_2() + shift_block_2() + reverse_block_2() +
            positional_block_2() + shift_block_3() +
            number_block() + letter_value_block_2())


def keyboard_block_2():
    cipher = C.keyboard('left')
    return [
        ('a keyboard code, one letter to the left',
         [D.encode_item(cipher, 'HOUSE', 'MOVIE'),
          D.encode_item(cipher, 'CROWN', 'SMILE'),
          D.encode_item(cipher, 'STONE', 'FIELD'),
          D.encode_item(cipher, 'NIGHT', 'YOUTH')]),
    ]


def shift_block_2():
    cipher = C.shift(5)
    return [
        ('a letter shift of five',
         [D.encode_item(cipher, 'TABLE', 'HOUSE'),
          D.encode_item(cipher, 'PLANT', 'CLOUD'),
          D.encode_item(cipher, 'BRAIN', 'CHAIR'),
          D.decode_to_plain_item(cipher, 'FIELD')]),
    ]


def reverse_block_2():
    cipher = C.reverse_shift(3)
    return [
        ('backwards, then a shift of three',
         [D.encode_item(cipher, 'STONE', 'BRAIN'),
          D.encode_item(cipher, 'GRAPE', 'HONEY'),
          D.encode_item(cipher, 'LEMON', 'MONEY'),
          D.decode_to_plain_item(cipher, 'OCEAN')]),
    ]


def letter_value_block_2():
    return [
        ('letter values, a second set',
         [D.letter_value_item('NIGHT'),
          D.value_sum_item('RIVER'),
          D.letter_value_item('SHEEP'),
          D.value_sum_item('QUEEN'),
          D.letter_value_item('ZEBRA')]),
    ]


PAPERS = [
    {'id': 'cod-01', 'topic': 'Coding\u2013Decoding',
     'title': 'Coding\u2013Decoding 01 \u2014 Shifts, Positions, Reversals, Keyboard',
     'note': 'Four alphabet ciphers, each established by one example and applied '
             'three or four times, plus letter-value questions.',
     'blocks': coding_1()},
    {'id': 'cod-02', 'topic': 'Coding\u2013Decoding',
     'title': 'Coding\u2013Decoding 02 \u2014 A Second Side of Each Cipher',
     'note': 'The same four cipher families turned round: a leftward keyboard '
             'code, a shift of five, a reversal of three, and digit codes.',
     'blocks': coding_2()},
]


def check():
    for p in PAPERS:
        n = sum(len(b[1]) for b in p['blocks'])
        assert n == 25, '%s has %d items' % (p['id'], n)
        prompts = set()
        for label, items, *_ in p['blocks']:
            for q in items:
                assert len(q['options']) == 4, q['prompt']
                assert len(set(q['options'])) == 4, q['prompt']
                assert q['prompt'] not in prompts, \
                    '%s repeats a prompt: %s' % (p['id'], q['prompt'][:70])
                prompts.add(q['prompt'])
                for field in ('prompt', 'explanation', 'shortcut', 'trap'):
                    assert '%d' not in q[field] and '{0}' not in q[field], q[field]
                # an option is a word, a number, or a hyphenated letter-value
                # code -- never a stray placeholder or an empty string
                for opt in q['options']:
                    assert re.match(r'^[A-Z]+$|^[0-9]+$|^[0-9]+(-[0-9]+)+$', opt), \
                        'option %r in %r' % (opt, q['prompt'][:60])
    return True


if __name__ == '__main__':
    check()
    for p in PAPERS:
        print(p['id'], sum(len(b[1]) for b in p['blocks']))
    print()
    for p in PAPERS:
        for label, items, *_ in p['blocks']:
            print('%s / %s' % (p['id'], label))
            for q in items:
                print('   %-88s %s' % (q['prompt'][:88], q['options'][q['answer']]))
