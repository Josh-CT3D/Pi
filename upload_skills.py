import anthropic
import os
from dotenv import load_dotenv

load_dotenv()

# Initialize Anthropic client
client = anthropic.Anthropic(
    api_key=os.environ.get("ANTHROPIC_API_KEY")
)

print("=" * 60)
print("SPY Options Agent - Skills Upload")
print("=" * 60)

# Upload risk management skill
print("\n[1/2] Uploading Risk Management Skill...")
try:
    with open("skills/risk-management-skill.zip", "rb") as f:
        risk_skill = client.beta.skills.create(
            display_title="SPY Risk Management",
            files=[f],
            betas=["skills-2025-10-02"]
        )
    
    print(f"✓ Success: {risk_skill.id}")
    print(f"  Version: {risk_skill.version}")
except Exception as e:
    print(f"✗ Error: {e}")
    exit(1)

# Upload market analysis skill
print("\n[2/2] Uploading Market Analysis Skill...")
try:
    with open("skills/market-analysis-skill.zip", "rb") as f:
        analysis_skill = client.beta.skills.create(
            display_title="SPY Market Analysis",
            files=[f],
            betas=["skills-2025-10-02"]
        )
    
    print(f"✓ Success: {analysis_skill.id}")
    print(f"  Version: {analysis_skill.version}")
except Exception as e:
    print(f"✗ Error: {e}")
    exit(1)

# List all skills to verify
print("\n" + "=" * 60)
print("All Skills in Workspace:")
print("=" * 60)

skills = client.beta.skills.list(betas=["skills-2025-10-02"])
for skill in skills.data:
    print(f"  • {skill.display_title}: {skill.id}")

# Save skill IDs for integration
print("\n" + "=" * 60)
print("Saving Skill IDs to .env...")
print("=" * 60)

# Append to .env file
with open(".env", "a") as f:
    f.write(f"\n# Agent Skills (added {os.popen('date').read().strip()})\n")
    f.write(f"RISK_SKILL_ID={risk_skill.id}\n")
    f.write(f"ANALYSIS_SKILL_ID={analysis_skill.id}\n")

print(f"✓ Appended to .env file")
print(f"\nRISK_SKILL_ID={risk_skill.id}")
print(f"ANALYSIS_SKILL_ID={analysis_skill.id}")

print("\n" + "=" * 60)
print("Skills uploaded successfully!")
print("=" * 60)
print("\nNext step: Run 'python test_skills.py' to verify integration")