import os
from traceback import format_exc
from main_utils.main_handler import MainHandler




if __name__ == '__main__':

    main_handler = MainHandler()

    try:
        main_handler.run()

    except:
        print(f"NEWS Chunker Failed:\n\n{format_exc()}")
        raise




