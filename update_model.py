"""
Update OpenAI Model Configuration
"""
import os
import sys
import io
from pathlib import Path

# Fix Windows encoding
if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Model options (Updated 2025)
MODELS = {
    "1": {
        "name": "gpt-5-mini",
        "description": "🔥 Latest GPT-5 lightweight model - Best choice for 2025",
        "cost": "$",
        "recommended": True
    },
    "2": {
        "name": "gpt-5",
        "description": "Latest flagship model - PhD-level performance",
        "cost": "$$$",
        "recommended": True
    },
    "3": {
        "name": "gpt-4.1-mini",
        "description": "GPT-4.1 lightweight - Alternative to gpt-5-mini",
        "cost": "$",
        "recommended": True
    },
    "4": {
        "name": "gpt-4o-mini",
        "description": "Previous generation lightweight (2024)",
        "cost": "$",
        "recommended": False
    },
    "5": {
        "name": "gpt-4o",
        "description": "Previous generation flagship (2024)",
        "cost": "$$",
        "recommended": False
    },
    "6": {
        "name": "gpt-4-turbo",
        "description": "GPT-4 optimized version",
        "cost": "$$$",
        "recommended": False
    },
    "7": {
        "name": "o1-preview",
        "description": "Reasoning model for complex problems",
        "cost": "$$$$",
        "recommended": False
    }
}

def update_env_model(model_name):
    """Update model in .env file"""
    env_path = Path(".env")
    
    if not env_path.exists():
        print("Error: .env file not found")
        return False
    
    # Read current content
    with open(env_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    # Update model line
    updated = False
    for i, line in enumerate(lines):
        if line.startswith("OPENAI_MODEL="):
            old_model = line.split("=")[1].strip()
            lines[i] = f"OPENAI_MODEL={model_name}\n"
            updated = True
            print(f"\nUpdated model:")
            print(f"  From: {old_model}")
            print(f"  To:   {model_name}")
            break
    
    if not updated:
        # Add model line if not exists
        lines.append(f"\nOPENAI_MODEL={model_name}\n")
        print(f"\nAdded model configuration: {model_name}")
    
    # Write back
    with open(env_path, 'w', encoding='utf-8') as f:
        f.writelines(lines)
    
    return True

def main():
    print("=" * 60)
    print("OpenAI Model Update Tool")
    print("=" * 60)
    print("\nAvailable models:\n")
    
    for key, model in MODELS.items():
        star = " ⭐ RECOMMENDED" if model["recommended"] else ""
        print(f"{key}. {model['name']}{star}")
        print(f"   {model['description']}")
        print(f"   Cost: {model['cost']}")
        print()
    
    choice = input("Select model (1-5) or 'q' to quit: ").strip()
    
    if choice.lower() == 'q':
        print("Cancelled.")
        return
    
    if choice not in MODELS:
        print("Invalid choice!")
        return
    
    selected_model = MODELS[choice]
    
    print(f"\nYou selected: {selected_model['name']}")
    print(f"Description: {selected_model['description']}")
    
    confirm = input("\nConfirm update? (y/n): ").strip().lower()
    
    if confirm == 'y':
        if update_env_model(selected_model['name']):
            print("\n✅ Model updated successfully!")
            print("\nNext steps:")
            print("  1. Restart API server: python api_server.py")
            print("  2. New queries will use the updated model")
            print(f"  3. Model: {selected_model['name']}")
        else:
            print("\n❌ Failed to update model")
    else:
        print("Update cancelled.")

if __name__ == "__main__":
    main()

