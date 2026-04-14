import requests
import time

# Define categories and keywords
categories = {
    "technology": ["AI", "software", "tech", "code", "computer", "data", "cloud", "API", "GPU", "LLM"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": ["NFL", "NBA", "FIFA", "sport", "game", "team", "player", "league", "championship"],
    "science": ["research", "study", "space", "physics", "biology", "discovery", "NASA", "genome"],
    "entertainment": ["movie", "film", "music", "Netflix", "game", "book", "show", "award", "streaming"]
}

headers = {"User-Agent": "TrendPulse/1.0"}

def fetch_top_story_ids(limit=500):
    '''Fetch top story IDs from Hacker News API''' 
    try:
        response = requests.get("https://hacker-news.firebaseio.com/v0/topstories.json", headers=headers)
        response.raise_for_status()
        print(f"✓ Successfully fetched {len(response.json()[:limit])} top story IDs")
        return response.json()[:limit]
    except requests.RequestException as e:
        print(f"✗ Failed to fetch top story IDs: {e}")
        return []

def fetch_story_details(story_id):
    '''Fetch details for a single story''' 
    try:
        url = f"https://hacker-news.firebaseio.com/v0/item/{story_id}.json"
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"✗ Failed to fetch story {story_id}: {e}")
        return None

def categorize_story(story):
    '''Categorize a story based on keywords in its title''' 
    if not story or "title" not in story:
        return None
    title = story["title"].lower()
    for category, keywords in categories.items():
        for keyword in keywords:
            if keyword.lower() in title:
                return category
    return None

def main():
    '''Main function to fetch and categorize stories from Hacker News''' 
    print("Starting TrendPulse API data collection...\n")
    
    # Fetch top story IDs
    story_ids = fetch_top_story_ids()
    if not story_ids:
        print("No story IDs fetched. Exiting.")
        return
    
    raw_stories = []
    
    # Fetch details for each story
    print(f"\nFetching details for {len(story_ids)} stories...")
    for idx, story_id in enumerate(story_ids, 1):
        story = fetch_story_details(story_id)
        if story:
            raw_stories.append(story)
            if idx % 50 == 0:
                print(f"  Progress: {idx}/{len(story_ids)} stories fetched")
        time.sleep(0.1)  # Small delay between requests to avoid rate limiting
    
    print(f"\n✓ Successfully fetched {len(raw_stories)} story details")
    
    # Organize stories by category
    categorized_stories = {cat: [] for cat in categories}
    
    print(f"\nCategorizing {len(raw_stories)} stories...")
    for story in raw_stories:
        category = categorize_story(story)
        if category:
            categorized_stories[category].append(story)
        time.sleep(0.05)  # Small delay between categorization
    
    # Print categorization summary
    print("\n=== Categorization Summary ===")
    total_categorized = 0
    for category, stories in categorized_stories.items():
        print(f"{category}: {len(stories)} stories")
        total_categorized += len(stories)
    
    print(f"\nTotal categorized: {total_categorized}/{len(raw_stories)}")
    print(f"Uncategorized: {len(raw_stories) - total_categorized}")
    
    # Print sample stories per category
    print("\n=== Sample Stories by Category ===")
    for category, stories in categorized_stories.items():
        if stories:
            print(f"\n{category.upper()} (showing first 3):")
            for story in stories[:3]:
                print(f"  - ID: {story.get('id')}\n    Title: {story.get('title')}\n    URL: {story.get('url', 'N/A')}\n    Score: {story.get('score', 0)}\n    Author: {story.get('by', 'N/A')}")
        time.sleep(2)  # Wait 2 seconds between category processing

if __name__ == "__main__":
    main()