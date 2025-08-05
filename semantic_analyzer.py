import ollama

class SemanticAnalyzer:
    def __init__(self, model='llama3'):
        self.model = model

    def analyze_contract(self, contract_text):
        prompt = f"""
You're an AI assistant. Analyze the following employee contract and extract:

1. Key highlights and benefits of the contract.
2. Risks to the employee.
3. Risks to the employer.
4. Why an employee should or should not join.
5. Confidential summary for internal HR use only.

Contract Text:
\"\"\"
{contract_text}
\"\"\"

Return your answer in structured JSON format.
"""
        response = ollama.chat(
            model=self.model,
            messages=[{"role": "user", "content": prompt}]
        )
        return response['message']['content']
