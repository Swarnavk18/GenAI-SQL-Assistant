from datetime import datetime


def log_query(
    question,
    sql_query,
    result,
    final_answer=None,
    correction_applied=False,
    original_sql=None
):

    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    with open(
        "logs/query_log.txt",
        "a",
        encoding="utf-8"
    ) as file:

        file.write("\n")
        file.write("=" * 80 + "\n")

        file.write(
            f"Timestamp: {timestamp}\n"
        )

        file.write(
            f"Question: {question}\n"
        )

        if correction_applied:

            file.write(
                "Correction Applied: YES\n"
            )

            file.write(
                f"Original SQL: {original_sql}\n"
            )

        if correction_applied:

            file.write(
                "Correction Applied: YES\n"
            )

            file.write(
                f"Original SQL: {original_sql}\n"
            )

            file.write(
                f"Final SQL: {sql_query}\n"
            )

        file.write(
            f"Result: {result}\n"
        )

        if final_answer:

            file.write(
                f"Answer: {final_answer}\n"
            )

        file.write(
            "=" * 80 + "\n"
        )