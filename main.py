# Quest 1 - Multi-step Content Agent
# Planner -> Researcher -> Writer -> Reviewer

logs = []
def log(tool, detail):
    logs.append(f"- [{tool}] {detail}")
    print(f"[{tool}] {detail}")

# 1. PLANNER
print("\n=== 1. PLANNER ===")
log("planner", "Topic: Why Chai is Pakistan's Favourite Drink")
log("planner", "Plan: Blog + 3 Social Posts + Newsletter")

# 2. RESEARCHER
print("\n=== 2. RESEARCHER ===")
log("researcher_search", "Searched: chai culture in Pakistan")
facts = [
    "Chai is served at dhabas across Pakistan. [Source: Wikipedia - Chai]",
    "Doodh Patti is a popular milk tea in Pakistan. [Source: Wikipedia - Doodh Patti]",
]
log("researcher_search", "Found 2 facts with sources")

# 3. WRITER
print("\n=== 3. WRITER ===")
log("writer", "Wrote blog draft")
log("writer", "Wrote 3 social posts")
log("writer", "Wrote newsletter")

blog = """# Why Chai is Pakistan's Favourite Drink
Chai is served at dhabas across Pakistan. [Source: Wikipedia - Chai]
Doodh Patti is a popular milk tea in Pakistan. [Source: Wikipedia - Doodh Patti]
Chai brings families together after dinner. [NO SOURCE]"""

posts = [
    "Post 1: Chai + Rain = Best Combo! What's your chai style? #ChaiTime",
    "Post 2: Doodh Patti is a popular milk tea in Pakistan. [Source: Wikipedia - Doodh Patti]",
    "Post 3: Our chai is the best in the world! [NO SOURCE]",
]

newsletter = "This week: New Doodh Patti recipe! Chai is served at dhabas across Pakistan. [Source: Wikipedia - Chai]"

# 4. REVIEWER
print("\n=== 4. REVIEWER ===")
def reviewer(text, name):
    if "[NO SOURCE]" in text:
        log("reviewer", f"CAUGHT in {name}: Claim without source - FLAGGED!")
        return text + " [REVIEWER FLAG: Add source or remove]"
    else:
        log("reviewer", f"{name} passed - all claims have sources")
        return text

blog = reviewer(blog, "Blog")
posts = [reviewer(p, f"Post {i+1}") for i, p in enumerate(posts)]
newsletter = reviewer(newsletter, "Newsletter")

print("\n=== FINAL CONTENT PACK ===")
print(blog)
for p in posts: print(p)
print(newsletter)

print("\n=== LOGS ===")
for l in logs: print(l)
