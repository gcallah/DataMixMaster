"""
Since I (Nathan) am using my own github account, the PR's are authored by me.
Due to this, I cannot add myself as a reviewer automatically.
Solution: Create a GitHub app/bot to create the PR.
"""
from github import Github
import os

HEAD_BRANCH = 'staging'
BASE_BRANCH = 'master'
ORGANIZATION = 'AthenaKouKou'
REPO_NAME = 'APIMixMaster'
TOKEN = os.getenv('GITHUB_TOKEN')
REVIEWERS = ['gcallah', 'seanckaneohe', 'NathanConroy', 'mthrndr']


def get_prs():
    prs_ = repo.get_pulls(base=BASE_BRANCH, head=HEAD_BRANCH)
    return prs_ if prs_.totalCount else None


def generate_pr():
    head_branch = repo.get_branch(HEAD_BRANCH)
    base_branch = repo.get_branch(BASE_BRANCH)
    head_commit = head_branch.commit
    body = head_commit.commit.message
    title = 'Auto PR due to push to staging'
    pr = repo.create_pull(base=base_branch.name, head=head_branch.name,
                          body=body,
                          maintainer_can_modify=True, title=title,)

    pr.create_review_request(reviewers=REVIEWERS, team_reviewers=[])
    print(f'Created PR: {pr.html_url}')


def notify_pr_exists():
    print('PR already exists. The push should have updated the PR.')
    for pr in prs:
        print(pr.html_url)
    exit(0)


if __name__ == "__main__":
    if not TOKEN:
        raise EnvironmentError(
            "Could not find github token. It is required to make an API "
            "call to create a PR. "
            "Please set it in your environment and re-start the build.")
    hub = Github(TOKEN)
    org = hub.get_organization(login=ORGANIZATION)
    repo = org.get_repo(name=REPO_NAME)
    # Do not try to create a new PR if there is a PR out already.
    if prs := get_prs():
        notify_pr_exists()
    generate_pr()
