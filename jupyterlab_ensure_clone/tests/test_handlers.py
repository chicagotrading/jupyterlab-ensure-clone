import json

import pytest
from tornado.httpclient import HTTPError


async def test_get_example(jp_fetch):
    with pytest.raises(HTTPError, match="HTTP 405: Method Not Allowed"):
        await jp_fetch("jupyterlab-ensure-clone")


async def test_post_missing_repo_url_env_var(jp_fetch):
    with pytest.raises(HTTPError, match="HTTP 400"):
        await jp_fetch("jupyterlab-ensure-clone", method="POST", body=json.dumps({}))


async def test_post_unset_repo_url_env_var(jp_fetch):
    with pytest.raises(HTTPError, match="HTTP 400"):
        await jp_fetch(
            "jupyterlab-ensure-clone",
            method="POST",
            body=json.dumps({"repoUrlEnvVar": "JUPYTERLAB_ENSURE_CLONE_DEFINITELY_UNSET_VAR"}),
        )
