# Attendence/clients.py
from supabase import create_client
from github import Github
from .config import get_env
from .logger import get_logger

logger = get_logger(__name__)


def create_supabase_client():
    """
    Create and return a supabase client using st.secrets or env variables.
    """
    try:
        url = get_env("SUPABASE_URL")
        key = get_env("SUPABASE_KEY")
        if not url or not key:
            raise RuntimeError("SUPABASE_URL / SUPABASE_KEY are not set.")
        client = create_client(url, key)
        return client
    except Exception as e:
        logger.exception("Failed to create Supabase client")
        raise


def create_github_repo():
    """
    Create and return a (Github, repo) tuple.
    If GitHub settings are not provided, returns (None, None).
    """
    try:
        token = get_env("GITHUB_TOKEN")
        repo_name = get_env("GITHUB_REPO")

        # ❌ username not needed
        if not token or not repo_name:
            logger.info(
                "GitHub credentials not fully configured; GitHub features will be disabled.")
            return None, None

        gh = Github(token)

        # ✅ DEBUG (very important)
        user = gh.get_user()
        logger.info(f"Authenticated GitHub user: {user.login}")

        # ✅ Try to get repo, else create it
        try:
            repo = user.get_repo(repo_name)
            logger.info(f"Using existing repo: {repo.name}")
        except Exception:
            repo = user.create_repo(repo_name)
            logger.info(f"Created new repo: {repo.name}")

        return gh, repo

    except Exception as e:
        logger.warning(f"Failed to create GitHub repo client: {str(e)}")
        logger.info("GitHub features will be disabled.")
        return None, None
