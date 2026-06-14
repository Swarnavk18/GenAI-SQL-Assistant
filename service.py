from logger import log_query
from llm import generate
from prompt import SYSTEM_PROMPT, schema
from db import get_connection
from utils import clean_sql
from sql_corrector import correct_sql

MAX_RETRIES = 1


def is_safe_sql(sql):

    sql_upper = sql.strip().upper()

    forbidden_keywords = [
        "DROP",
        "DELETE",
        "UPDATE",
        "ALTER",
        "TRUNCATE",
        "INSERT",
        "CREATE",
        "GRANT",
        "REVOKE"
    ]

    if not sql_upper.startswith("SELECT"):
        return False

    for keyword in forbidden_keywords:
        if keyword in sql_upper:
            return False

    return True


def process_question(
    question,
    history=None
):

    conversation_context = ""

    if history:

        for msg in history[-6:]:

            role = msg.get(
                "role",
                "user"
            )

            content = msg.get(
                "content",
                ""
            )

            conversation_context += (
                f"{role}: {content}\n"
            )

    correction_applied = False
    original_sql = None
    result = []

    # -------------------------
    # Generate SQL
    # -------------------------

    response = generate(
            f"""
            {SYSTEM_PROMPT}

                Conversation History:

            {conversation_context}

            Current Question:

            {question}
            """
        )

    sql_query = clean_sql(response)
    
    print("\n====================")
    print("QUESTION:")
    print(question)

    print("\nGENERATED SQL:")
    print(sql_query)
    print("====================")

    if not is_safe_sql(sql_query):

        return {
            "error": "Unsafe SQL query blocked."
        }

    retry_count = 0

    while retry_count <= MAX_RETRIES:

        try:

            conn = get_connection()
            cur = conn.cursor()

            cur.execute(sql_query)

            rows = cur.fetchall()

            result = [
                dict(row)
                for row in rows
            ]

            cur.close()
            conn.close()

            break

        except Exception as e:

            if retry_count >= MAX_RETRIES:

                return {
                    "error": str(e)
                }

            original_sql = sql_query

            corrected_sql = correct_sql(
                sql_query,
                str(e),
                schema
            )

            if not is_safe_sql(
                corrected_sql
            ):

                return {
                    "error":
                    "Corrected SQL blocked."
                }

            sql_query = corrected_sql

            correction_applied = True

            retry_count += 1

    # -------------------------
    # Natural Language Answer
    # -------------------------

    answer_prompt = f"""
    User Question:
    {question}

    Conversation History:
    {conversation_context}

    SQL Query:
    {sql_query}

    Database Result:
    {result}

    Answer naturally in English.
    """

    print("\nDATABASE RESULT:")
    print(result)
    answer = generate(answer_prompt)
    
    print("\nFINAL ANSWER:")
    print(answer)
    print("====================")

    log_query(
        question=question,
        sql_query=sql_query,
        result=result,
        final_answer=answer,
        correction_applied=correction_applied,
        original_sql=original_sql
    )

    return {
        "question": question,
        "sql_query": sql_query,
        "result": result,
        "answer": answer
    }