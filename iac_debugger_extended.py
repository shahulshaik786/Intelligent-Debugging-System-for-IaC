import re
import sys
import openai 
import os
openai.api_key = os.getenv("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")  # ✅ safer method


# Define rules for Terraform
TERRAFORM_RULES = {
    r'resource\s+".+"\s+".+"\s+\{': "✔ Valid resource block found.",
    r'variable\s+".+"\s+\{': "✔ Valid variable block found.",
    r'=\s*null': "⚠ Avoid using 'null' without conditions.",
    r'#\s*TODO': "⚠ Remove TODO comments before production.",
    r'resource\s+".*"\s+".*"\s*\}': "⚠ Empty resource block found.",
    r'"[A-Z]{3,}"': "⚠ Check for unresolved environment variables or placeholders.",
    r'#\s*resource\s+".*"\s+".*"\s+\{': "⚠ Resource block is commented out. Review before enabling.",
    r'variable\s+".+"\s+\{.*\}': "⚠ Unused variable. Check if it's needed.",
    r'provider\s+".+"': "⚠ Missing or invalid provider. Ensure provider is configured.",
    r'(aws_secret_access_key|aws_access_key_id|password|secret)\s*=\s*".+"': "⚠ Hardcoded sensitive data found. Use environment variables or secrets manager.",
    r'aws_.*_deprecated': "⚠ Deprecated resource. Check for newer alternatives.",
    r'aws_instance\s+".*"\s+\{.*\bsecurity_group\b.*\}': "⚠ Missing security group. Ensure security group is configured for the resource.",
    r'^\t+': "⚠ Tabs detected. Use spaces for indentation.",
    r'=\s*""': "⚠ Empty string found. Check if this should be configured."
}

# Define rules for Ansible YAML
ANSIBLE_RULES = {
    r'-\s+name:\s+.+': "✔ Task name declared.",
    r'^\s*hosts:\s+.+': "✔ Hosts defined.",
    r'^\s*become:\s+(true|false)': "✔ Privilege escalation explicitly set.",
    r'^\s*shell:\s+.+': "⚠ Use 'shell' carefully. Prefer 'command' module when possible.",
    r'^\s*register:\s+.+': "✔ Output registered for reuse.",
    r'^\s*ignore_errors:\s*true': "⚠ Be cautious: ignoring errors may hide critical failures.",
    r'#\s*TODO': "⚠ Remove TODO comments before deployment.",
    r'^\s*vars:\s*$': "✔ Variable block detected. Check if all variables are used.",
    r'^\s*with_items:\s+.+': "✔ Looping over items. Ensure idempotency.",
    r'^\s*debug:\s*msg=.*': "⚠ Debug messages present. Remove before production."
}

def detect_file_type(file_path):
    if file_path.endswith(".tf"):
        return "terraform"
    elif file_path.endswith(".yml") or file_path.endswith(".yaml"):
        return "ansible"
    else:
        return None

def analyze_file(file_path):
    file_type = detect_file_type(file_path)
    if not file_type:
        print("❌ Unsupported file format. Please provide a .tf, .yml, or .yaml file.")
        return

    rules = TERRAFORM_RULES if file_type == "terraform" else ANSIBLE_RULES
    print(f"\n🔍 Analyzing ({file_type.upper()}): {file_path}")

    validations = 0
    warnings = 0
    matches_found = False

    with open(file_path, 'r') as f:
        lines = f.readlines()

    for line_num, line in enumerate(lines, start=1):
        for pattern, message in rules.items():
            if re.search(pattern, line):
                print(f"[Line {line_num}] {message} → {line.strip()}")
                matches_found = True
                if message.startswith("✔"):
                    validations += 1
                elif message.startswith("⚠"):
                    warnings += 1

                    # # ✨ AI Suggestion for warning
                    # start = max(0, line_num - 2)
                    # end = min(len(lines), line_num + 3)
                    # code_block = ''.join(lines[start:end])
                    # suggestion = get_ai_fix(file_type, code_block)
                    # print(f"\n💡 AI Suggestion:\n{suggestion}\n")

    if warnings == 0:
        print("✅ All clear! Your IaC file passed the checks and is ready for deployment.")
    else:
        print(f"\n📊 Summary: {validations} validations, {warnings} warnings detected.")
# penai.api_key = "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"  # 🔐 Replace with your actual API key

def get_ai_fix(file_type, code_block):
    prompt = f"""You're an expert in {file_type} Infrastructure as Code.
Identify and fix the problems in the following code block. Return the corrected version with brief comments:

{code_block}
"""
    try:
        response = openai.ChatCompletion.create(
            model="gpt-4",  # or use "gpt-3.5-turbo"
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
            max_tokens=300
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"⚠️ AI Suggestion Failed: {str(e)}"




if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python iac_debugger_extended.py <file.tf|file.yml>")
    else:
        analyze_file(sys.argv[1])



