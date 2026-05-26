from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Dataset
jobs = [
    "Data Scientist Python Machine Learning",
    "Web Developer JavaScript React HTML CSS",
    "AI Engineer Python Deep Learning",
    "Data Analyst SQL Excel Python",
    "Cybersecurity Analyst Networking Linux"
]

# User input
user_skills = input("Enter your skills: ")

# Combine text
all_text = jobs + [user_skills]

# Convert to TF-IDF vectors
vectorizer = TfidfVectorizer()

vectors = vectorizer.fit_transform(all_text)

# Compute similarity
similarity = cosine_similarity(vectors[-1], vectors[:-1])

# Rank jobs
scores = list(enumerate(similarity[0]))

scores = sorted(scores, key=lambda x: x[1], reverse=True)

print("\nTop Recommendations:")

for index, score in scores[:3]:
    print(f"{jobs[index]}  (Score: {score:.2f})")