from contract_parser import ContractParser
from semantic_analyzer import SemanticAnalyzer

def main():
    file_path = "sample_contract.pdf"  # Replace with your file
    parser = ContractParser(file_path)
    contract_text = parser.extract_text()

    if not contract_text:
        print("Contract text extraction failed.")
        return

    analyzer = SemanticAnalyzer()
    analysis = analyzer.analyze_contract(contract_text)

    print("\n📊 Contract Analysis:\n")
    print(analysis)

if __name__ == "__main__":
    main()
