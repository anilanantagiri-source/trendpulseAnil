import json
import datetime


def extract_fields(posts):
    extracted_data = []
    for post in posts:
        data = {
            'post_id': post['id'],
            'title': post['title'],
            'category': post['category'],
            'score': post['score'],
            'num_comments': post['num_comments'],
            'author': post['author'],
            'collected_at': datetime.datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S') # current timestamp
        }
        extracted_data.append(data)
    return extracted_data


if __name__ == '__main__':
    # [Assuming other code for fetching and categorizing posts exists here]

    # Extract fields after categorization
    posts = [...]  # Replace with actual post fetching logic
    extracted_data = extract_fields(posts)
    
    # Save to JSON file
    with open('stories_data.json', 'w') as json_file:
        json.dump(extracted_data, json_file, indent=4)
