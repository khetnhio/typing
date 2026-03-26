# Training typing prompts organized by difficulty level
# Each level focuses on a specific skill set

# Level 1: Home row only (asdfghjkl;)
HOME_ROW_ONLY = [
    "asdf asdf asdf asdf asdf",
    "fdsa fdsa fdsa fdsa fdsa",
    "jkl; jkl; jkl; jkl; jkl;",
    ";lkj ;lkj ;lkj ;lkj ;lkj",
    "asdf jkl; asdf jkl; asdf",
    "fdsa ;lkj fdsa ;lkj fdsa",
    "a sad dad had a lad",
    "a flask has a glass",
    "a lad had a salad",
    "a dad has a flask"
]

# Level 2: Second row only (qwertyuiop)
SECOND_ROW_ONLY = [
    "qwert qwert qwert qwert qwert",
    "treqw treqw treqw treqw treqw",
    "poiuy poiuy poiuy poiuy poiuy",
    "yuipo yuipo yuipo yuipo yuipo",
    "qwerty qwerty qwerty qwerty",
    "poiuyt poiuyt poiuyt poiuyt",
    "we pour our power",
    "you pour your power",
    "we try our power",
    "you try your power"
]

# Level 3: Third row only (zxcvbnm,.)
THIRD_ROW_ONLY = [
    "zxcv zxcv zxcv zxcv zxcv",
    "vcxz vcxz vcxz vcxz vcxz",
    "bnm, bnm, bnm, bnm, bnm,",
    ",mnb ,mnb ,mnb ,mnb ,mnb",
    "zxcvbn zxcvbn zxcvbn zxcvbn",
    ",mnbvc ,mnbvc ,mnbvc ,mnbvc",
    "zxc vbn zxc vbn zxc",
    "vbn zxc vbn zxc vbn",
    "zxc, vbn. zxc, vbn.",
    "vbn. zxc, vbn. zxc,"
]

# Level 4: Punctuation only (.,!?;:)
PUNCTUATION_ONLY = [
    ".,!? .,!? .,!? .,!? .,!?",
    "!?., !?., !?., !?., !?.,",
    ";:., ;:., ;:., ;:., ;:.,",
    ".,;:!? .,;:!? .,;:!? .,;:!?",
    "!?;:., !?;:., !?;:., !?;:.,",
    ".,!?;: .,!?;: .,!?;: .,!?;:",
    ";:!?., ;:!?., ;:!?., ;:!?.,",
    ".,;: .,;: .,;: .,;: .,;:",
    "!?;: !?;: !?;: !?;: !?;:",
    ".,!? .,!? .,!? .,!? .,!?"
]

# Level 5: Capitalization (focus on capital letters)
CAPITALIZATION = [
    "The Quick Brown Fox Jumps Over",
    "A Quick Fox Jumps Over The",
    "The Lazy Dog Jumps Over",
    "A Brown Fox Jumps Quickly",
    "The Quick Fox Ran Over",
    "A Lazy Dog Ran Over",
    "The Brown Fox Jumps Over",
    "A Quick Dog Jumps Over",
    "The Lazy Fox Ran Over",
    "A Quick Brown Dog Jumps"
]

# Level 6: Numbers only (0-9)
NUMBERS_ONLY = [
    # "12345 12345 12345 12345 12345",
    # "54321 54321 54321 54321 54321",
    # "01234 01234 01234 01234 01234",
    # "43210 43210 43210 43210 43210",
    # "56789 56789 56789 56789 56789",
    # "98765 98765 98765 98765 98765",
    # "123 456 789 012 345",
    # "987 654 321 098 765",
    # "1234567890 1234567890",
    # "0987654321 0987654321",
    # "1234567890 1234567890 1234567890 1234567890 1234567890",
    # "0987654321 0987654321 0987654321 0987654321 0987654321",
    # "1234567890 1234567890 1234567890 1234567890 1234567890",
    # "04683916 2983461 1234987 1650374 1987236 2908746 123048",
    "1234 9872 0561 29873 10965 2934 15601 29873 1649283 1064298 12987 123 1 2 3 4 69 74 0 2 60 39 864 92 83 65 1230987 6482 936",
    "658 493 629 936 101 109 100 101 102 103 104 105 106 107 108 109 110 111 112 113 114 115",
    "164 968 916 927 3854 102 8475 3016 2973 9265 9280 0023 1092 5555 5555 4444 22222 1892 1986 1096 2938 1993 1994 1995",
    "2001 2002 2003 2004 2005 2006 2007 2008 2009 2010 2011 2012 2013 2014 2015 2016 2017 2018 2019 2020 2021 2022 2023 2024 2025",
    "1901 1902 1903 1904 1905 1906 1907 1908 1909 1910 1911 1912 1913 1914 1915 1916 1917 1918 1919 1920 1921 1922 1923 1924 1925",
]

# Level 7: Special characters only (@#$%&*+=/)
SPECIAL_CHARS_ONLY = [
    "@#$% @#$% @#$% @#$% @#$%",
    "%$#@ %$#@ %$#@ %$#@ %$#@",
    "&*+= &*+= &*+= &*+= &*+=",
    "=+*& =+*& =+*& =+*& =+*&",
    "/@#$ /@#$ /@#$ /@#$ /@#$",
    "$#@/ $#@/ $#@/ $#@/ $#@/",
    "@#$%&*+=/ @#$%&*+=/",
    "/=+*&%$#@ /=+*&%$#@",
    "@# $% &* += /@ #$",
    "$# @% &* =+ /$ #@"
]

# Dictionary mapping level names to their prompts
TRAINING_LEVELS = {
    'home_row': {
        'name': 'Home Row Only',
        'description': 'Practice with home row keys: asdfghjkl;',
        'prompts': HOME_ROW_ONLY
    },
    'second_row': {
        'name': 'Second Row Only',
        'description': 'Practice with second row keys: qwertyuiop',
        'prompts': SECOND_ROW_ONLY
    },
    'third_row': {
        'name': 'Third Row Only',
        'description': 'Practice with third row keys: zxcvbnm,.',
        'prompts': THIRD_ROW_ONLY
    },
    'punctuation': {
        'name': 'Punctuation Only',
        'description': 'Practice with punctuation marks: .,!?;:',
        'prompts': PUNCTUATION_ONLY
    },
    'capitalization': {
        'name': 'Capitalization',
        'description': 'Practice with capital letters',
        'prompts': CAPITALIZATION
    },
    'numbers': {
        'name': 'Numbers Only',
        'description': 'Practice with numbers: 0-9',
        'prompts': NUMBERS_ONLY
    },
    'special_chars': {
        'name': 'Special Characters Only',
        'description': 'Practice with special characters: @#$%&*+=/',
        'prompts': SPECIAL_CHARS_ONLY
    }
}

# Ordered list of levels for progression
TRAINING_LEVEL_ORDER = [
    'home_row',
    'second_row',
    'third_row',
    'punctuation',
    'capitalization',
    'numbers',
    'special_chars'
]
