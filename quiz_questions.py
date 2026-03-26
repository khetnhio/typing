# Quiz data with 50 Python programming questions
QUIZ_DATA = [
    # Easy questions (17 total)
    {
        "question": "What is the correct way to create a list in Python?",
        "options": ["list = []", "list = ()", "list = {}", "list = ''"],
        "correct": 0,
        "difficulty": "easy",
        "explanation": "Square brackets [] are used to create lists in Python. Parentheses () create tuples, curly braces {} create dictionaries or sets, and single quotes '' create strings."
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["function", "def", "define", "func"],
        "correct": 1,
        "difficulty": "easy",
        "explanation": "The 'def' keyword is used to define functions in Python. This is followed by the function name and parameters in parentheses."
    },
    {
        "question": "What does the 'len()' function do?",
        "options": ["Returns the length of an object", "Creates a new list", "Converts to lowercase", "Removes whitespace"],
        "correct": 0,
        "difficulty": "easy",
        "explanation": "The len() function returns the number of items in an object like strings, lists, tuples, dictionaries, etc."
    },
    {
        "question": "How do you start a comment in Python?",
        "options": ["//", "/*", "#", "--"],
        "correct": 2,
        "difficulty": "easy",
        "explanation": "Python uses the # symbol to start single-line comments. Everything after # on that line is ignored by the interpreter."
    },
    {
        "question": "What is the output of: print(2 ** 3)?",
        "options": ["6", "8", "9", "5"],
        "correct": 1,
        "difficulty": "easy",
        "explanation": "The ** operator performs exponentiation. 2 ** 3 means 2 raised to the power of 3, which equals 8."
    },
    {
        "question": "Which of the following is NOT a valid variable name in Python?",
        "options": ["_variable", "variable2", "2variable", "my_variable"],
        "correct": 2,
        "difficulty": "easy",
        "explanation": "Variable names in Python cannot start with a number. '2variable' is invalid because it starts with '2'. Valid names can start with letters or underscores."
    },
    {
        "question": "What is the correct way to import the 'math' module?",
        "options": ["include math", "import math", "using math", "require math"],
        "correct": 1,
        "difficulty": "easy",
        "explanation": "The 'import' keyword is used to import modules in Python. 'import math' brings the entire math module into your program."
    },
    {
        "question": "What is the output of: print('Hello' + 'World')?",
        "options": ["Hello World", "HelloWorld", "Hello+World", "Error"],
        "correct": 1,
        "difficulty": "easy",
        "explanation": "String concatenation with the + operator joins strings together directly without adding spaces. 'Hello' + 'World' results in 'HelloWorld'."
    },
    {
        "question": "How do you convert a string to an integer in Python?",
        "options": ["int(string)", "string.toInt()", "convert(string)", "integer(string)"],
        "correct": 0,
        "difficulty": "easy",
        "explanation": "The int() function converts a string containing a valid integer to an integer type. For example, int('42') returns 42."
    },
    {
        "question": "What does 'self' refer to in Python class methods?",
        "options": ["The class itself", "The current instance", "The parent class", "A global variable"],
        "correct": 1,
        "difficulty": "easy",
        "explanation": "'self' refers to the current instance of the class. It's used to access instance variables and methods within the class."
    },
    {
        "question": "Which data type is used to store True/False values?",
        "options": ["integer", "string", "boolean", "float"],
        "correct": 2,
        "difficulty": "easy",
        "explanation": "Boolean data type stores True or False values. In Python, these are represented as True and False (with capital letters)."
    },
    {
        "question": "What is the correct way to print 'Hello World' in Python?",
        "options": ["echo 'Hello World'", "print('Hello World')", "console.log('Hello World')", "printf('Hello World')"],
        "correct": 1,
        "difficulty": "easy",
        "explanation": "The print() function is used to output text in Python. print('Hello World') displays the text to the console."
    },
    {
        "question": "Which symbol is used for string formatting in Python 3.6+?",
        "options": ["%", "&", "f", "@"],
        "correct": 2,
        "difficulty": "easy",
        "explanation": "F-strings (formatted string literals) use 'f' before the quotes. For example: f'Hello {name}' where {name} is replaced with the variable's value."
    },
    {
        "question": "What does the 'type()' function return?",
        "options": ["The value of a variable", "The type of an object", "The size of an object", "The memory address"],
        "correct": 1,
        "difficulty": "easy",
        "explanation": "The type() function returns the data type of an object. For example, type(42) returns <class 'int'>."
    },
    {
        "question": "How do you create an empty dictionary?",
        "options": ["dict = []", "dict = ()", "dict = {}", "dict = ''"],
        "correct": 2,
        "difficulty": "easy",
        "explanation": "Empty dictionaries are created using curly braces {}. You can also use dict() constructor, but {} is more common."
    },
    {
        "question": "Which keyword is used to create a class in Python?",
        "options": ["class", "def", "object", "create"],
        "correct": 0,
        "difficulty": "easy",
        "explanation": "The 'class' keyword is used to define a new class in Python. For example: class MyClass: defines a class named MyClass."
    },
    {
        "question": "What is the result of 10 % 3 in Python?",
        "options": ["3", "1", "0", "10"],
        "correct": 1,
        "difficulty": "easy",
        "explanation": "The % operator returns the remainder of division. 10 divided by 3 is 3 with remainder 1, so 10 % 3 equals 1."
    },

    # Medium questions (16 total)
    {
        "question": "What does the 'range(5)' function generate?",
        "options": ["[1, 2, 3, 4, 5]", "[0, 1, 2, 3, 4]", "[0, 1, 2, 3, 4, 5]", "[1, 2, 3, 4]"],
        "correct": 1,
        "difficulty": "medium",
        "explanation": "range(5) generates numbers from 0 up to (but not including) 5. So it produces 0, 1, 2, 3, 4. Range always starts at 0 by default and excludes the end value."
    },
    {
        "question": "How do you check if a key exists in a dictionary?",
        "options": ["key.exists(dict)", "key in dict", "dict.has_key(key)", "dict.contains(key)"],
        "correct": 1,
        "difficulty": "medium",
        "explanation": "The 'in' operator checks if a key exists in a dictionary. 'key in dict' returns True if the key exists, False otherwise. This is the most Pythonic way."
    },
    {
        "question": "Which method is used to add an element to the end of a list?",
        "options": ["add()", "insert()", "append()", "push()"],
        "correct": 2,
        "difficulty": "medium",
        "explanation": "The append() method adds a single element to the end of a list. For example, my_list.append(5) adds 5 to the end of my_list."
    },
    {
        "question": "How do you create a tuple with one element?",
        "options": ["(5)", "(5,)", "[5]", "{5}"],
        "correct": 1,
        "difficulty": "medium",
        "explanation": "To create a single-element tuple, you need a comma after the element: (5,). Without the comma, (5) is just parentheses around an integer, not a tuple."
    },
    {
        "question": "What does 'break' do in a loop?",
        "options": ["Continues to next iteration", "Exits the loop", "Pauses the loop", "Restarts the loop"],
        "correct": 1,
        "difficulty": "medium",
        "explanation": "The 'break' statement immediately exits the current loop, skipping any remaining iterations and code after the break within the loop."
    },
    {
        "question": "Which operator is used for floor division in Python?",
        "options": ["/", "//", "%", "**"],
        "correct": 1,
        "difficulty": "medium",
        "explanation": "The // operator performs floor division, which divides and rounds down to the nearest integer. For example, 7 // 2 equals 3."
    },
    {
        "question": "What is the correct syntax for a while loop?",
        "options": ["while (condition):", "while condition:", "while condition", "while: condition"],
        "correct": 1,
        "difficulty": "medium",
        "explanation": "While loops in Python use the syntax 'while condition:' followed by an indented block. The colon is required, but parentheses around the condition are optional."
    },
    {
        "question": "What does the 'strip()' method do?",
        "options": ["Converts to lowercase", "Removes whitespace from ends", "Splits the string", "Reverses the string"],
        "correct": 1,
        "difficulty": "medium",
        "explanation": "The strip() method removes whitespace (spaces, tabs, newlines) from the beginning and end of a string. It doesn't affect whitespace in the middle."
    },
    {
        "question": "Which of these is used for exception handling in Python?",
        "options": ["try/catch", "try/except", "handle/error", "catch/throw"],
        "correct": 1,
        "difficulty": "medium",
        "explanation": "Python uses try/except blocks for exception handling. Code that might raise an exception goes in the try block, and error handling goes in the except block."
    },
    {
        "question": "What is the correct way to open a file for reading?",
        "options": ["open('file.txt', 'r')", "read('file.txt')", "file('file.txt')", "open('file.txt', 'read')"],
        "correct": 0,
        "difficulty": "medium",
        "explanation": "The open() function opens files. The first parameter is the filename, the second is the mode. 'r' means read mode, which is also the default."
    },
    {
        "question": "What is the difference between '==' and 'is' in Python?",
        "options": ["No difference", "'==' compares values, 'is' compares identity", "'is' compares values, '==' compares identity", "Both compare identity"],
        "correct": 1,
        "difficulty": "medium",
        "explanation": "'==' checks if two objects have the same value, while 'is' checks if two variables refer to the exact same object in memory (identity)."
    },
    {
        "question": "What does list.extend() do?",
        "options": ["Adds one element", "Adds multiple elements from an iterable", "Removes elements", "Sorts the list"],
        "correct": 1,
        "difficulty": "medium",
        "explanation": "extend() adds all elements from an iterable (like another list) to the end of the list. Unlike append(), which adds the entire iterable as a single element."
    },
    {
        "question": "Which method removes and returns the last element of a list?",
        "options": ["remove()", "delete()", "pop()", "pull()"],
        "correct": 2,
        "difficulty": "medium",
        "explanation": "The pop() method removes and returns the last element of a list. You can also specify an index: pop(0) removes the first element."
    },
    {
        "question": "What is a lambda function in Python?",
        "options": ["A built-in function", "An anonymous function", "A class method", "A variable type"],
        "correct": 1,
        "difficulty": "medium",
        "explanation": "Lambda functions are anonymous (unnamed) functions that can be defined inline. They're useful for short, simple functions. Syntax: lambda arguments: expression."
    },
    {
        "question": "What does the 'zip()' function do?",
        "options": ["Compresses files", "Combines multiple iterables", "Sorts a list", "Reverses a string"],
        "correct": 1,
        "difficulty": "medium",
        "explanation": "zip() combines multiple iterables (lists, tuples, etc.) element by element, returning tuples. For example, zip([1,2], ['a','b']) gives [(1,'a'), (2,'b')]."
    },
    {
        "question": "How do you handle multiple exceptions in Python?",
        "options": ["except Exception1, Exception2:", "except (Exception1, Exception2):", "except Exception1 or Exception2:", "except Exception1 and Exception2:"],
        "correct": 1,
        "difficulty": "medium",
        "explanation": "Multiple exceptions are handled using a tuple in the except clause: except (Exception1, Exception2):. This catches either exception type."
    },

    # Hard questions (17 total)
    {
        "question": "What is the output of: [x for x in range(3) for y in range(2)]?",
        "options": ["[0, 1, 2]", "[0, 0, 1, 1, 2, 2]", "[(0,0), (0,1), (1,0), (1,1), (2,0), (2,1)]", "[0, 1, 2, 0, 1]"],
        "correct": 1,
        "difficulty": "hard",
        "explanation": "This nested list comprehension iterates x through [0,1,2] and for each x, y goes through [0,1]. Only x is included in the result, so each x value appears twice: [0, 0, 1, 1, 2, 2]."
    },
    {
        "question": "What is the difference between deep copy and shallow copy?",
        "options": ["No difference", "Deep copy copies references, shallow copy copies objects", "Shallow copy copies references, deep copy copies objects recursively", "Both copy references"],
        "correct": 2,
        "difficulty": "hard",
        "explanation": "Shallow copy creates a new object but inserts references to the original nested objects. Deep copy creates a new object and recursively copies all nested objects too."
    },
    {
        "question": "What does the '__init__' method do in a Python class?",
        "options": ["Initializes the class", "Creates an instance", "Defines class variables", "Acts as a constructor"],
        "correct": 3,
        "difficulty": "hard",
        "explanation": "__init__ is the constructor method that's automatically called when creating a new instance of a class. It initializes the instance with initial values."
    },
    {
        "question": "What is the result of: bool([])?",
        "options": ["True", "False", "None", "Error"],
        "correct": 1,
        "difficulty": "hard",
        "explanation": "Empty collections (lists, tuples, dictionaries, sets) are considered 'falsy' in Python. bool([]) returns False because the list is empty."
    },
    {
        "question": "What does the '*args' parameter do in a function?",
        "options": ["Passes keyword arguments", "Passes variable number of positional arguments", "Passes a list", "Passes a dictionary"],
        "correct": 1,
        "difficulty": "hard",
        "explanation": "*args allows a function to accept any number of positional arguments. They are collected into a tuple inside the function."
    },
    {
        "question": "What is a decorator in Python?",
        "options": ["A design pattern", "A function that modifies another function", "A class inheritance method", "A variable annotation"],
        "correct": 1,
        "difficulty": "hard",
        "explanation": "A decorator is a function that takes another function as input and extends its behavior without explicitly modifying it. They use the @decorator_name syntax."
    },
    {
        "question": "What does 'yield' keyword do?",
        "options": ["Returns a value", "Creates a generator", "Pauses execution", "Ends a function"],
        "correct": 1,
        "difficulty": "hard",
        "explanation": "'yield' creates a generator function. When called, it returns a generator object that can be iterated over, yielding values one at a time and maintaining state between calls."
    },
    {
        "question": "What is the output of: print(1, 2, 3, sep='-')?",
        "options": ["1 2 3", "1-2-3", "1,2,3", "123"],
        "correct": 1,
        "difficulty": "hard",
        "explanation": "The 'sep' parameter in print() specifies what to print between the arguments. sep='-' makes it print dashes between each argument: '1-2-3'."
    },
    {
        "question": "What is method resolution order (MRO) in Python?",
        "options": ["Order of method calls", "Order of method definitions", "Order of inheritance resolution", "Order of class creation"],
        "correct": 2,
        "difficulty": "hard",
        "explanation": "MRO determines the order in which parent classes are searched when looking for a method in multiple inheritance. Python uses C3 linearization algorithm."
    },
    {
        "question": "What does the '__call__' method allow you to do?",
        "options": ["Call a class", "Make an instance callable like a function", "Call parent methods", "Call static methods"],
        "correct": 1,
        "difficulty": "hard",
        "explanation": "__call__ makes instances of a class callable like functions. When you write instance(), Python calls instance.__call__()."
    },
    {
        "question": "What is the difference between 'staticmethod' and 'classmethod'?",
        "options": ["No difference", "staticmethod takes 'cls', classmethod takes 'self'", "classmethod takes 'cls', staticmethod takes no special parameter", "Both take 'self'"],
        "correct": 2,
        "difficulty": "hard",
        "explanation": "classmethod takes 'cls' (the class) as first parameter and can access class variables. staticmethod takes no special parameter and can't access class or instance data."
    },
    {
        "question": "What does the 'enumerate()' function return?",
        "options": ["A list of values", "A list of indices", "An iterator of tuples (index, value)", "A dictionary"],
        "correct": 2,
        "difficulty": "hard",
        "explanation": "enumerate() returns an iterator that produces tuples containing the index and value of each element. For example, enumerate(['a','b']) gives [(0,'a'), (1,'b')]."
    },
    {
        "question": "What is the purpose of the '__name__' variable?",
        "options": ["Stores the class name", "Stores the module name", "Stores the function name", "Stores the variable name"],
        "correct": 1,
        "difficulty": "hard",
        "explanation": "__name__ contains the name of the current module. When a script is run directly, __name__ equals '__main__'. This is used in the pattern 'if __name__ == '__main__':"
    },
    {
        "question": "What does 'super()' do in Python?",
        "options": ["Creates a superclass", "Calls the parent class method", "Makes a class superior", "Creates multiple inheritance"],
        "correct": 1,
        "difficulty": "hard",
        "explanation": "super() provides access to methods in a parent class from a child class. It's commonly used to call the parent's __init__ method from the child's __init__."
    },
    {
        "question": "What is the output of: {1, 2, 3} & {2, 3, 4}?",
        "options": ["{1, 2, 3, 4}", "{2, 3}", "{1, 4}", "Error"],
        "correct": 1,
        "difficulty": "hard",
        "explanation": "The & operator performs set intersection, returning elements that are in both sets. {1, 2, 3} & {2, 3, 4} returns {2, 3}."
    },
    {
        "question": "What does the 'with' statement do?",
        "options": ["Creates a context manager", "Imports modules", "Defines a function", "Creates a loop"],
        "correct": 0,
        "difficulty": "hard",
        "explanation": "The 'with' statement creates a runtime context for executing a block of code. It's commonly used for file handling to ensure proper cleanup even if an error occurs."
    },
    {
        "question": "What is the difference between '__str__' and '__repr__' methods?",
        "options": ["No difference", "__str__ for users, __repr__ for developers", "__repr__ for users, __str__ for developers", "Both are the same"],
        "correct": 1,
        "difficulty": "hard",
        "explanation": "__str__ should return a human-readable string for end users. __repr__ should return a string that could recreate the object, mainly for developers and debugging."
    }
] 