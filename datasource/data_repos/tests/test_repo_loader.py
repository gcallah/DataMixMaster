import pytest

import datasource.data_repos.repo_loader as rldr


def test_repos_arent_loaded():
    """
    Make sure that before we do anything, the repos register as not loaded.
    """
    assert not rldr.repos_are_loaded()


@pytest.mark.skip('Must figure out how to check this with empty db.')
def test_load_repos():
    rldr.load_repos()
    assert rldr.repos_are_loaded()
    rldr.clear_repos()  # don't mess up other tests!
