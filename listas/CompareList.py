def evaluar_respuestas(questions, user_answers):
    resultados = []

    for q in questions:
        qid = q["id"]
        correcta = q["correct_answer"]
        respuesta_usuario = user_answers.get(qid, None)
        estado = "OK" if respuesta_usuario == correcta else "Incorrecta"

        resultados.append({
            "id": qid,
            "pregunta": q["label"],
            "respuesta_correcta": correcta,
            "respuesta_usuario": respuesta_usuario,
            "estado": estado
        })

    return resultados

questions = [
    {
        "id": "Q1_ACCOUNT_OPEN",
        "order": 1,
        "label": "¿En qué mes y año fue abierta su cuenta corriente principal?",
        "answer_options": [
            {"key": "E1", "label": "Enero de 2018"},
            {"key": "E2", "label": "Mayo de 2020"},
            {"key": "E3", "label": "Octubre de 2017"},
            {"key": "E4", "label": "Ninguna de las anteriores"}
        ],
        "correct_answer": "E3"
    },
    {
        "id": "Q2_LAST_PURCHASE",
        "order": 2,
        "label": "¿Cuál de las siguientes compras realizó utilizando los últimos dígitos 1234?",
        "answer_options": [
            {"key": "C1", "label": "Vuelo internacional a Madrid (Marzo 2024)"},
            {"key": "C2", "label": "Compra de un teléfono móvil en tienda física"},
            {"key": "C3", "label": "Pago de servicio de streaming anual (Netflix/HBO)"},
            {"key": "C4", "label": "Ninguna de las anteriores"}
        ],
        "correct_answer": "C3"
    },
    {
        "id": "Q3_CREDIT_LIMIT",
        "order": 3,
        "label": "¿Cuál es el límite de crédito más cercano a su cuenta de ahorro principal?",
        "answer_options": [
            {"key": "L1", "label": "USD 5.000"},
            {"key": "L2", "label": "USD 7.500"},
            {"key": "L3", "label": "USD 10.000"},
            {"key": "L4", "label": "No aplica"}
        ],
        "correct_answer": "L2"
    }
]

user_answers = {
    "Q1_ACCOUNT_OPEN": "E3",
    "Q2_LAST_PURCHASE": "C2",
    "Q3_CREDIT_LIMIT": "L2"
}

# Ejecutar comparación
resultado_final = evaluar_respuestas(questions, user_answers)

# Mostrar resultados
for r in resultado_final:
    print(f"{r['pregunta']}")
    print(f" → Tu respuesta: {r['respuesta_usuario']} | Correcta: {r['respuesta_correcta']} | Estado: {r['estado']}")
    print()
