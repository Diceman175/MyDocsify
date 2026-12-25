import base64
import sys

from github import Github, GithubException

from settings import COMMIT_MESSAGE, GH_API_URL, GH_TOKEN, REPOSITORY


class GithubRepo:
    def __init__(self):
        self.COMMIT_MESSAGE=COMMIT_MESSAGE

        # Automatic GitHub API detection.
        g = Github(base_url=GH_API_URL, login_or_token=GH_TOKEN)

        try:
            self.repo = g.get_repo(REPOSITORY)
        except GithubException:
            print(
                "Authentication Error. Try saving a GitHub Token in your Repo Secrets or Use the GitHub Actions Token, which is automatically used by the action."
            )
            sys.exit(1)
        try:
            self.contents_repo = self.repo.get_readme()
        except Exception:  # noqa: BLE001 - any readme fetch failure is fatal and reported
            print(
                "The readme cannot be obtained!"
            )
            sys.exit(1)

    def save_readme(self, new_readme):
        """Commit to a branch and open a PR (the default branch requires PRs)."""
        branch = "update-credly-badges"
        base = self.repo.default_branch
        ref = f"heads/{branch}"
        try:
            self.repo.get_git_ref(ref).edit(self.repo.get_branch(base).commit.sha, force=True)
        except GithubException:
            self.repo.create_git_ref(f"refs/{ref}", self.repo.get_branch(base).commit.sha)

        self.repo.update_file(
            path=self.contents_repo.path,
            message=self.COMMIT_MESSAGE,
            content=new_readme,
            sha=self.contents_repo.sha,
            branch=branch,
        )

        owner = self.repo.owner.login
        if not list(self.repo.get_pulls(state="open", head=f"{owner}:{branch}", base=base)):
            self.repo.create_pull(
                title=self.COMMIT_MESSAGE,
                body="Automated update of Credly badges in the README.",
                head=branch,
                base=base,
            )

    def get_readme(self):
        return str(base64.b64decode(self.contents_repo.content), "utf-8")
