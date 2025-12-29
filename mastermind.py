import random
from string import ascii_letters, digits

class MasterMindException(Exception):
    pass

class MasterMind:
    
    DEFAULT_CODE_LENGTH = 4
    DEFAULT_MAX_GUESS_ATTEMPTS = 12
    DEFAULT_SYMBOL_COUNT = 8
    DEFAULT_ALLOW_DUPLICATES = False

    SYMBOLS_VALUES = digits + ascii_letters

    def __init__(
        self,
        code_length = DEFAULT_CODE_LENGTH,
        max_guess_attempts = DEFAULT_MAX_GUESS_ATTEMPTS,
        symbol_count = DEFAULT_SYMBOL_COUNT,
        allow_duplicates = DEFAULT_ALLOW_DUPLICATES,
    ):
        self.code_length = code_length
        self.max_guess_attempts = max_guess_attempts
        self.symbol_count = symbol_count
        self.allow_duplicates = allow_duplicates

        self.__code = None
        self.__guess_attempts = []

    @property
    def possible_symbols(self):
        return self.SYMBOLS_VALUES[0:self.symbol_count]

    @property
    def code(self):
        return self.__code

    @property
    def is_code_set(self):
        return self.__code is not None
    
    @property
    def guess_attempts(self):
        return [*self.__guess_attempts]
    
    @property
    def last_guess_attempt(self):

        if self.guess_attempts_count == 0:
            return None

        return self.guess_attempts[-1]
    
    @property
    def is_code_guessed(self):
        return (
            self.is_code_set 
            and self.last_guess_attempt == self.code
        )
    
    @property
    def guess_attempts_count(self):
        return len(self.guess_attempts)

    @property
    def is_game_finished(self):
        return (
            self.guess_attempts_left <= 0
            or self.is_code_guessed    
        )
    
    @property
    def is_game_won(self):
        return (
            self.is_game_finished
            and self.is_code_guessed
        )
    
    @property
    def is_game_lost(self):
        return (
            self.is_game_finished
            and not self.is_code_guessed
        )
    
    @property
    def guess_attempts_left(self):
        return self.max_guess_attempts - self.guess_attempts_count

    @code.setter
    def code(self, value: str):
        self.__code = self.validate_code(code=value)

    def clear_code(self):
        self.__code = None
    
    def clear_guess_attempts(self):
        self.__guess_attempts = []
        
    def start_game(self):
        
        self.clear_guess_attempts()

        if not self.is_code_set:
            self.set_random_code()

    def compare_code(self, given_code: str):

        code_len = len(self.code)
        given_code_len = len(given_code)

        if code_len != given_code_len:
            raise MasterMindException("Given code must be the same size as the current game code.")

        correctly_placed = []
        correctly_guessed = []

        for code_char_index, code_char in enumerate(self.code):
            given_code_char_at_index = given_code[code_char_index]
            
            if given_code_char_at_index == code_char:
                correctly_placed.append(code_char)
            
            elif code_char in given_code:
                code_char_count = given_code.count(code_char)
                correctly_guessed_char_count = correctly_guessed.count(code_char)

                if code_char_count > correctly_guessed_char_count:
                    correctly_guessed.append(code_char)

        return (
            len(correctly_placed),
            len(correctly_guessed),
        )


    def compare_last_attempt_code(self):

        if self.last_guess_attempt is None:
            raise MasterMindException("You must make at least one guess attempt to comare its code.")

        return self.compare_code(given_code=self.last_guess_attempt)

    def make_a_guess(self, guess_code: str):

        if self.is_game_finished:
            raise MasterMindException("The game is finished, you can no longer make a guess.")

        guess_code = self.validate_code(code=guess_code)
        self.__guess_attempts.append(guess_code)
        # guessed, placed = attempt.compare_to(code=self.code)


    def set_random_code(self):
        self.code = self.generate_random_code()

    def validate_code(self, code: str):
        code = code.strip()
        code_charset = set(code)
        possible_symbols = set(self.possible_symbols)
        unsupported_symbols = code_charset - possible_symbols

        is_code_length_valid = len(code) == self.code_length

        if not is_code_length_valid:
            raise MasterMindException(f"Code must be {self.code_length} chars long.")

        contains_unsupported_symbols = len(unsupported_symbols) > 0
        
        if contains_unsupported_symbols:
            raise MasterMindException(f"Code must contain chars only from this set: {possible_symbols}")
        
        contains_duplicates = len(code) != len(code_charset)

        if contains_duplicates and not self.allow_duplicates:
            raise MasterMindException(f"Code must not contain any duplicated chars.")
        
        return code

    def generate_random_code(self):
        chosen_symbols_list = [*self.possible_symbols]
        
        if self.allow_duplicates:
            chosen_symbols_list = random.choices(chosen_symbols_list, k=self.code_length)
        else:
            random.shuffle(chosen_symbols_list)
            chosen_symbols_list = chosen_symbols_list[0:self.code_length]
        
        return ''.join(chosen_symbols_list)

    def to_dict(self):
        return {
            "guess_attempts_count": self.guess_attempts_count,
            "guess_attempts_left": self.guess_attempts_left,
            "is_game_finished": self.is_game_finished,
            "is_code_guessed": self.is_code_guessed,
            "is_code_set": self.is_code_set,
            "is_game_won": self.is_game_won,
            "is_game_lost": self.is_game_lost,
            "last_attempt": self.last_guess_attempt,
            "last_attempt_compare": self.compare_last_attempt_code(),
        }