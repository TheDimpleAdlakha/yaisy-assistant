import json
import os

MEMORY_FILE = os.path.join(os.path.dirname(__file__), "memory.json")

def load_memories():
    """Load memories from the JSON file. Returns a list of strings."""
    if not os.path.exists(MEMORY_FILE):
        return []
    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []

def save_memory(fact):
    """Append a new fact to the memory file."""
    memories = load_memories()
    if fact not in memories:
        memories.append(fact)
        with open(MEMORY_FILE, "w", encoding="utf-8") as f:
            json.dump(memories, f, indent=4)
