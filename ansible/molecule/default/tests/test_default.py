import os

def test_env_file_exists(host):
    env_file = host.file('/opt/monorepo/app/.env')
    assert env_file.exists
    assert env_file.user == 'deploy'
