from task_logging import log_inputs, log_output, log_task_start


class UserLanguagePreference:
    def __init__(self, languages_str):
        if languages_str:
            self.__languages = [lang.strip() for lang in languages_str.split(',')]
        else:
            self.__languages = []

    def add_lang(self, lang_str):
        if lang_str not in self.__languages:
            self.__languages.append(lang_str)

    def get_langs(self):
        return self.__languages
    
def run_task():
    initial_languages = "English, French"
    languages_to_add = ("German", "French")
    log_task_start("Task 1: Manage user language preferences")
    log_inputs(initial_languages=initial_languages, languages_to_add=languages_to_add)

    ulp = UserLanguagePreference(initial_languages)
    initial_preferences = ulp.get_langs().copy()
    ulp.add_lang(languages_to_add[0])
    after_adding_german = ulp.get_langs().copy()
    ulp.add_lang(languages_to_add[1])

    log_output({
        "initial_preferences": initial_preferences,
        "after_adding_german": after_adding_german,
        "after_attempting_to_append_french": ulp.get_langs(),
    })


if __name__ == "__main__":
    run_task()