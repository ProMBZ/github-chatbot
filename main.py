import streamlit as st
import requests
import os
from dotenv import load_dotenv

# Load GitHub token securely
load_dotenv()
TOKEN = os.getenv("GITHUB_TOKEN")
USERNAME = os.getenv("GITHUB_USERNAME")

# GitHub API headers
HEADERS = {
    "Authorization": f"token {TOKEN}",
    "Accept": "application/vnd.github.v3+json"
}

st.set_page_config(page_title="GitHub Master Control", page_icon="🐙", layout="wide")
st.markdown("""
    <style>
        body {background-color: #0d1117; color: white;}
        .stButton>button {background-color: #238636; color: white; border-radius: 8px;}
        .stTextInput>div>div>input {border-radius: 8px; border: 1px solid #30363d;}
        .stMarkdown {color: #c9d1d9;}
    </style>
""", unsafe_allow_html=True)

st.title("🐙 GitHub Master Control")

# Authentication
password = st.text_input("Enter Password:", type="password")
if password != "mbz@123":
    st.error("❌ Incorrect password! Access denied.")
    st.stop()

# Function to search for a repository
def search_repo(repo_name):
    url = f"https://api.github.com/search/repositories?q={repo_name}+user:{USERNAME}"
    response = requests.get(url, headers=HEADERS)
    if response.status_code == 200:
        repos = response.json().get("items", [])
        return [{"name": repo["name"], "url": repo["html_url"]} for repo in repos]
    return []

# Function to create a repository
def create_repo(repo_name, private=True):
    url = "https://api.github.com/user/repos"
    data = {"name": repo_name, "private": private}
    response = requests.post(url, json=data, headers=HEADERS)
    if response.status_code == 201:
        return response.json()["html_url"]
    return None

# Function to list all repositories
def list_repos():
    url = f"https://api.github.com/users/{USERNAME}/repos"
    response = requests.get(url, headers=HEADERS)
    if response.status_code == 200:
        return [{"name": repo["name"], "url": repo["html_url"]} for repo in response.json()]
    return []

# Function to create an issue in a repository
def create_issue(repo_name, issue_title, issue_body):
    url = f"https://api.github.com/repos/{USERNAME}/{repo_name}/issues"
    data = {"title": issue_title, "body": issue_body}
    response = requests.post(url, json=data, headers=HEADERS)
    return response.status_code == 201

# Function to delete a repository
def delete_repo(repo_name):
    url = f"https://api.github.com/repos/{USERNAME}/{repo_name}"
    response = requests.delete(url, headers=HEADERS)
    return response.status_code == 204

menu = st.sidebar.radio("⚡ GitHub Actions", ["🔎 Search Repository", "📁 Create Repository", "📜 List Repositories", "🐛 Create Issue", "🗑️ Delete Repository"])

if menu == "🔎 Search Repository":
    st.subheader("🔍 Search for a GitHub Repository")
    repo_name = st.text_input("Enter repository name:")
    if st.button("Search 🔎", use_container_width=True):
        repos = search_repo(repo_name)
        if repos:
            for repo in repos:
                st.markdown(f"📂 [{repo['name']}]({repo['url']})")
        else:
            st.error("❌ No repositories found.")

elif menu == "📁 Create Repository":
    st.subheader("🚀 Create a GitHub Repository")
    repo_name = st.text_input("Enter repository name:")
    private = st.checkbox("Private Repository", value=True)
    if st.button("Create Repository ✅", use_container_width=True):
        repo_url = create_repo(repo_name, private)
        if repo_url:
            st.success(f"🎉 Repository created successfully! [View Repo]({repo_url})")
        else:
            st.error("❌ Failed to create repository.")

elif menu == "📜 List Repositories":
    st.subheader("📜 Your GitHub Repositories")
    repos = list_repos()
    if repos:
        for repo in repos:
            st.markdown(f"📂 [{repo['name']}]({repo['url']})")
    else:
        st.error("❌ No repositories found.")

elif menu == "🐛 Create Issue":
    st.subheader("🐞 Create an Issue in a Repository")
    repo_name = st.text_input("Enter repository name:")
    issue_title = st.text_input("Enter issue title:")
    issue_body = st.text_area("Enter issue description:")
    if st.button("Submit Issue 🚀", use_container_width=True):
        if create_issue(repo_name, issue_title, issue_body):
            st.success("✅ Issue created successfully!")
        else:
            st.error("❌ Failed to create issue.")

elif menu == "🗑️ Delete Repository":
    st.subheader("⚠️ Delete a GitHub Repository")
    repo_name = st.text_input("Enter repository name to delete:")
    if st.button("Delete Repository ❌", use_container_width=True):
        if delete_repo(repo_name):
            st.success("🗑️ Repository deleted successfully!")
        else:
            st.error("❌ Failed to delete repository.")
