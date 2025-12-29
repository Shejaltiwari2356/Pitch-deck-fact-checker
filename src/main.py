import os
from dotenv import load_dotenv
from src.utils.file_handler import extract_text
from src.tools.search_tool import SearchTool
from src.agents.analyzer import AnalyzerAgent
from src.agents.researcher import Researcher
from src.agents.judge import Judge

load_dotenv()

def run_pipeline(file_name):
    search_tool = SearchTool()
    analyzer = AnalyzerAgent()
    researcher = Researcher(search_tool)
    judge = Judge()

    input_path = os.path.join("data", "input", file_name)
    text = extract_text(input_path)
    
    if not text:
        print("❌ Error: No text could be extracted from the file.")
        return None

    claims = analyzer.get_claims(text)
    print(f"✅ Extracted {len(claims)} claims.")
    
    final_reports = []
    for i, claim in enumerate(claims):
        print(f"--- Processing Claim {i+1} ---")
        evidence = researcher.run(claim)
        verdict = judge.give_verdict(claim, evidence)
        final_reports.append(f"CLAIM: {claim}\n{verdict}")

    # Synchronized saving logic
    base_name = os.path.splitext(file_name)[0]
    output_filename = f"report_{base_name}.txt"
    output_path = os.path.join("data", "output", output_filename)
    
    os.makedirs(os.path.join("data", "output"), exist_ok=True)
    
    full_content = "\n\n" + "="*30 + "\n\n".join(final_reports)
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(full_content)
    
    print(f"🎯 Finished! Content written to {output_path}")
    return output_path