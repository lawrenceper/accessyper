"""Accessyper: the open-source CLI-based typing app with screen readers in mind
This app was created with the goal of making it easy to learn how to type on a computer.
When something is printed to the terminal, it's usually spoken by the screen reader.
This app and its Lesson class allow the screen reader to speak typing instructions, spell sequences of characters, and read words aloud,
making it easier for teachers and IT departments to develop their own typing lessons.
Lessons are already included within this program to make it easy for beginners to get started, and for teachers and IT departments
to build new typing lessons.

It's name, accessyper, came from two words, accessible and typer. 
The app is fully open source under the MIT license, allowing developers to contribute, and teachers, IT departments, and developers to use this within a commercial setting, free of charge.

The inspiration from this app came from the lack of free, accessible typing tutors that don't require an Internet connection, and for people who simply cannot afford expensive software.
I believe that people with visual impairments should have equal access to technology and learning resources, which is why
I've made this app completely free of charge and open-source.
"""

import Levenshtein as lt
import statistics as stats

class TypingLesson:
    """Holds the structure for a typing lesson, with instructions, letters to type one at a time, and words to type.
    Args:
        instructions: A place for teachers, instructors, IT professionals, and developers to add instructions for the learner.
        sequencess: A list of strings of sequences of letters for the learner to type, these will be spoken by the screen reader one letter at a time.
        words: A list of words for the learner to type.
            The screen reader will read all words as they were written.
            If it's the first time a word is spoken, the screen reader will spell it out, and will not spell it on subsequent readings of the same word.
    Properties:
        typed_words: A list of already typed words by the learner, used to ignore spelling the word if it has already been typed.
        checked_strings: contains a list of numbers from 0 to 100, used to calculate overall accuracy."""
    def __init__(self, instructions = "", sequences = [], words = []):
        self.instructions = instructions
        self.sequences = sequences
        self.words = words
        self.typed_words = []
        self.checked_strings = []

    def spell(self, text):
        """Turns a string of characters into words for the screen reader to pronounce."""
        # The chars_to_words is a dictionary that holds the characters mapped to their spoken words.
        # It is organized as folllows:
        # Lower case letters first,
        # Upper case letters,
        # numbers (E.G. 5 becomes "five",
        #Punctuation marks, from left to right, top to bottom on an English US keyboard,
        # Punctuation marks accessed by holding the shift key, from left to right, top to bottom on an English US keyboard.).
        valid_chars = {
            **{i: i.upper() for i in "abcdefghijklmnopqrstuvwxyz"}, # This shows how to use the dictionary unwrapping operator to store only one dictionary, not a dictionary within a dictionary
            **{i:f"Cap {i}" for i in "abcdefghijklmnopqrstuvwxyz".upper()},
            '1':"One", '2':"Two", '3':"Three", '4':"Four", '5':"Five",
            '6':"Six", '7':"Seven", '8':"Eight", '9':"Nine", '10': "Ten",
            '`': "Grave accent", '-':"Dash", '=':"Equals",
            '[': "Left bracket", ']': "Right bracket", '\\': "Backslash",
            ';': "Semi colon", "'": "Apostrophe",
            ',':"Comma", '.': "Period", '/': "Slash",
            '~': "Tilda", '!': "Exclamation mark", '@':"At sign", '#': "Number sign", "$": "Dollar sign", '%':"Percent sign",
            '^':"Carrot", '&': "Ampersand", "*": "Asterisk", '(': "Left parenthesis", ')': "Right parenthesis", '_': "Underline", '+': "Plus Sign",
            '{': "Left brace", '}': "Right brace", '|': "Vertical line",
            ':': "Colon", '"': "Quotation Mark",
            '<': "Less than", '>': "Greater than", '?': "Question Mark",
            ' ': "Space"
        }
        return ", ".join([valid_chars.get(char, "Unknown key") for char in text])

    def check_string(self, typed_string, actual_string):
        """ checks to make sure if a string of letters was typed accurately.
        Args:
            typed_string: the string the learner has typed
            actual_string: the actual string as written in the lesson.
        It appends to self.checked_strings:
            100 if fully accurate to the letter,
            otherwise the percentage of how accurate the typed words were, using the Levenshtein algorythm."""

        if typed_string == actual_string:
            self.checked_strings.append(100)
        else:
            self.checked_strings.append(lt.ratio(typed_string, actual_string) * 100)

    def check_lesson(self):
        """Returns the average, or mean, of all the checked words."""
        if not self.checked_strings:
            return stats.mean(self.checked_strings)


    def give_instructions(self, instructions, prompt = "continue"):
        """Gives the user instructions and waits for the user to press enter.
        Args:
            instructions: the instructions to be spoken by the screen reader.
            prompt: the action that happens when the learner presses the enter key, examples include continue or start. Default 'continue'"""
        input(f"{instructions}\n\nPlease press Enter to {prompt}.")

    def type_chars(self, chars):
        """ prompts the learner to type a sequence of characters and press enter.
        Each character is spoken by the screen reader."""
        pass
    def type_word(self, word):
        """ prompts the learner to type a specific word or phrase.
        If the word or phrase has not yet been typed, the screen reader spells it.
        Pressing enter without typing anything will cause the same line to be printed with spellings, and therefore causing the screen reader to repeat the word and spell it again."""
        pass
    def start_lesson(self):
        """ start the lesson.
        Reads instructions to the learner, asking the learner to press enter to continue.
        Prompt the learner to type each character sequence from within the list of character strings.
        Prompt the user to type each word from within the word list.
        Accuracy results are displayed afterwards.
        Typed words and checked words list are cleared, resetting the state of the class."""
        pass

