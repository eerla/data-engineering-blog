---
layout: post
title: "Avoid these Newbie Mistakes by Unlocking the Art of Naming Python Objects: A Journey to Better Code!"
date: 2023-07-22
categories: data-engineering
tags: []
series: \"Data Engineering Myths"
canonical_url: "https://medium.com/@think-data/avoid-these-newbie-mistakes-by-unlocking-the-art-of-naming-python-objects-a-journey-to-better-code-5f666f20ea6a"
original_url: "https://medium.com/@think-data/avoid-these-newbie-mistakes-by-unlocking-the-art-of-naming-python-objects-a-journey-to-better-code-5f666f20ea6a"
---

### Unlock the Art of Naming Python Objects: A Journey to Better Code!

I have noticed that many people who write code in Python either disregard proper naming conventions or are unaware of them.

I strongly believe that, *“By adhering to proper naming conventions and selecting meaningful names, your Python code can be like a self-explaining tale.”*

The art of naming objects in a programming language! It’s astonishing how some programmers fail to grasp its significance. While adhering to proposed naming conventions is not mandatory, it undeniably enhances code readability and maintainability. Picture yourself starting a new project, only to be confronted with an immense codebase lacking proper naming patterns for functions, variables, and classes. Quite a nightmare, isn’t it? But fear not! Let’s explore a few do’s and don’ts while crafting code in Python — indeed, these principles apply to any programming language — for a smoother and more delightful coding experience!

**How to name**:

PEP 8 (Python Enhancement Proposal 8) provides guidelines for Python code, including naming conventions. Here are some common object types and their corresponding naming conventions with clear examples and notations:

Variables:

- Lowercase words separated by underscores (snake\_case).
- Examples: `age`, `name`, `is_active`, `total_count`

Constants:

- UPPERCASE words separated by underscores.
- Examples: `MAX_SIZE`, `PI`, `DEFAULT_TIMEOUT`

Functions and Methods:

- Lowercase words separated by underscores (snake\_case).
- Examples: `calculate_area`, `get_user_info`, `is_valid_input`

Classes:

- CamelCase, starting with an uppercase letter for each word.
- Examples: `Person`, `HttpRequest`, `UserAuthentication`

Modules:

- Lowercase words separated by underscores (snake\_case).
- Examples: `utils`, `data_processing`, `constants`

Packages:

- Lowercase words, can be singular or plural.
- Examples: `numpy`, `requests`, `django`

Private Variables and Functions:

- Start with a single underscore, followed by lowercase words separated by underscores.
- Examples: `_private_var`, `_process_data`, `_helper_function`

Protected Variables and Functions (convention, not enforced):

- Start with a single underscore, followed by lowercase words separated by underscores.
- Examples: `_protected_var`, `_perform_operation`

Class Attributes (variables and methods shared among all instances):

- Same naming conventions as regular variables and functions.
- Examples: `class_attribute`, `class_method`

Instance Variables:

- Same naming conventions as regular variables.
- Examples: `self.name`, `self.age`, `self.is_active`

Notations:

- When using acronyms or initialisms, follow the case of the letters in the acronym. For example: `XMLParser`, not `XmlParser`.
- Be descriptive with names, favoring clarity over brevity. For instance, use `total_count` instead of `cnt` or `num`.
- Avoid using single characters for variables unless they are loop iterators (e.g., `i`, `j`, `k`).

*Remember, following consistent naming conventions can greatly improve the readability and maintainability of your Python code. However, if you’re working on an existing project, it’s always a good practice to stick to the project’s established conventions.*

**How *NOT* to name:**

Here are some things you should not do:

*1. Avoid using reserved keywords:* Do not use Python reserved keywords as variable names, function names, or class names. For example, avoid names like \`print\`, \`list\`, \`str\`, or \`class\`.

*2. Don’t use ambiguous or non-descriptive names:* Use meaningful and descriptive names for variables, functions, and classes. Avoid names like \`a\`, \`temp\`, or \`xyz\`, which don’t convey the purpose of the object.

*3. Avoid single-letter variable names (except for loop counters):* Descriptive names are preferred to enhance code readability. Use names like \`index\` instead of \`i\`, \`user\_id\` instead of \`uid\`.

*4. Don’t use special characters in names:* Avoid using characters like \`@\`, \`$\`, or \`%\` in variable names, as it can lead to confusion and make the code less readable.

*5. Avoid starting names with numbers:* Variable names should not start with a number, as it’s not a valid identifier in Python.

*6. Don’t use leading and trailing underscores in names:* While using a single leading underscore is acceptable for private variables and functions, avoid using double leading underscores (name mangling) and trailing underscores, as they have special meanings in Python.

*7. Avoid abbreviations that aren’t clear:* If an abbreviation is not well-known or doesn’t make the code more readable, it’s best to use the full word instead.

*8. Don’t mix different naming styles:* Stick to one consistent naming convention throughout your codebase. Mixing styles like \`snake\_case\` and \`CamelCase\` can make the code confusing and harder to read.

*9. Avoid excessively long names:* While descriptive names are encouraged, excessively long names can make the code cumbersome to read. Find a balance between clarity and brevity.

*10. Don’t override Python built-in names:* Avoid using names that are already built-in functions, classes, or modules in Python, such as \`list\`, \`str\`, \`input\`, etc.

*11. Avoid using names with similar appearances:* For example, avoid having variables like \`l\` (lowercase L) and \`1\` (the number one) or \`O\` (capital letter O) and \`0\` (the number zero) that can be easily mistaken for one another.

*By following these guidelines and avoiding the mentioned naming pitfalls, you can write more maintainable and readable Python code, making it easier for yourself and others to understand and collaborate on your projects.*

---

*Originally published on [Medium](https://medium.com/@think-data/avoid-these-newbie-mistakes-by-unlocking-the-art-of-naming-python-objects-a-journey-to-better-code-5f666f20ea6a).*
