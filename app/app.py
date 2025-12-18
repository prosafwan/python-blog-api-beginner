from fastapi import FastAPI, HTTPException
# from app.test_schemas import PostCreate
from app.routers import user, auth
from app.core.db import init_db


app = FastAPI()

app.include_router(auth.router)
app.include_router(user.router)

@app.on_event("startup")
async def on_startup():
    await init_db()

@app.get("/")
def root():
    return {"message": "Welcome to the FastAPI application!"}

# text_posts={
#     1: {
#       "title": "Safwan Alamgir",
#       "description": "I am a software engineer"
#     },
#     2: {
#       "title": "Full-Stack Development",
#       "description": "Working with React, Next.js, FastAPI, and PostgreSQL"
#     },
#     3: {
#       "title": "Learning Everyday",
#       "description": "Exploring AI tools, backend architecture, and DevOps"
#     },
#     4: {
#       "title": "Problem Solving",
#       "description": "I enjoy fixing complex bugs and optimizing performance"
#     },
#     5: {
#       "title": "Open Source",
#       "description": "Contributing to tools that developers use daily"
#     },
#     6: {
#       "title": "Backend Architecture",
#       "description": "Designing scalable database structures and APIs"
#     },
#     7: {
#       "title": "Frontend UI/UX",
#       "description": "Building clean and accessible interfaces"
#     },
#     8: {
#       "title": "Security Best Practices",
#       "description": "Following XSS, CSRF, HTTPS, cookie security, and input validation"
#     },
#     9: {
#       "title": "Microservices",
#       "description": "Breaking large systems into smaller service units"
#     },
#     10: {
#       "title": "Cloud Deployment",
#       "description": "Using Docker, Vercel, Contabo VPS, and CI/CD pipelines"
#     },
#     11: {
#       "title": "Learning Rust",
#       "description": "Experimenting with high-performance backend systems"
#     },
#     12: {
#       "title": "AI Assist Tools",
#       "description": "Using LLMs for SQL generation and code analysis"
#     },
#     13: {
#       "title": "API Automation",
#       "description": "Automating repetitive backend tasks using scripts"
#     },
#     14: {
#       "title": "Database Optimization",
#       "description": "Indexing, caching, and query performance tuning"
#     },
#     15: {
#       "title": "DevOps Basics",
#       "description": "Containerization, monitoring, logging, and scaling"
#     },
#     16: {
#       "title": "Team Collaboration",
#       "description": "Working with Git, GitHub, and GitLab efficiently"
#     },
#     17: {
#       "title": "Testing Mindset",
#       "description": "Using unit tests, integration tests, and API test tools"
#     },
#     18: {
#       "title": "Mobile Development",
#       "description": "Building apps using React Native + Expo Router"
#     },
#     19: {
#       "title": "Learning Python Uv",
#       "description": "Using uv for fast Python project setup and dependency management"
#     },
#     20: {
#       "title": "Future Goals",
#       "description": "Mastering system design and contributing to large-scale products"
#     }
# }

# @app.get("/hello")
# def hello():
#     return {"message": "Hello, World!"}

# @app.get("/posts")
# def get_all_posts(limit:int = None):
#    if limit:
#        return list(text_posts.values())[:limit]
#    return text_posts


# @app.get("/posts/{post_id}")
# def get_post(post_id: int):
#     if post_id not in text_posts:
#         raise HTTPException(status_code=404, detail="Post not found")
#     return text_posts.get(post_id)

# @app.post("/posts")
# def create_post(post: PostCreate):
#     new_post = {"title": post.title, "description": post.content}
#     text_posts[len(text_posts) + 1] = new_post
#     return new_post