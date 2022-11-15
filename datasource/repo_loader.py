
"""
This module exists other knowledge of what reposed to load is in one place.
"""

import datasource.data_repos.data_repo as repo
import datasource.data_repos.data_source_repo as dsrc_repo
import datasource.data_repos.country_repo as crepo
import datasource.data_repos.state_repo as srepo


def load_repos():
    """
    Load all repos for all repo modules.
    """
    repo.load_repos()
    crepo.load_repos()
    srepo.load_repos()
    dsrc_repo.load_repos()


def clear_repos():
    """
    Load all repos for all repo modules.
    """
    repo.clear_repos()
    crepo.clear_repos()
    srepo.clear_repos()
    dsrc_repo.clear_repos()


def repos_are_loaded():
    return (crepo.repos_are_loaded()
            and repo.repos_are_loaded()
            and srepo.repos_are_loaded()
            and dsrc_repo.repos_are_loaded())
