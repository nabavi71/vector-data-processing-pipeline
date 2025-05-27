import os
from traceback import format_exc
from main_utils.main_handler import MainHandler




if __name__ == '__main__':

    dag_uid = os.environ.get("DAG_UID")
    main_handler = MainHandler()

    try:
        main_handler.run()

    except:
        print(f"NEWS Chunker Failed:\n\n{format_exc()}")
        raise




