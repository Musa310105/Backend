from database.queries import insert_log


def process_log(log_data):

    insert_log(log_data)

    return {
        "message": "Log processed successfully"
    }