from os import environ
from requests import Session
from json import loads

username = environ["GITHUB_USER"]
token = environ["GITHUB_TOKEN"]
run_id   = environ["RUN_ID"]

url = 'https://api.github.com/repos/{}'.format(environ['REPO'])

gh_session = Session()
gh_session.auth = (username, token)

def get_author(request):
    author = request["head_commit"]["author"]["name"].replace(" ", "")    
    return author

url += '/actions/runs/{}'
request = loads(gh_session.get(url.format(run_id)).text)
author = get_author(request)

with open(environ['GITHUB_OUTPUT'], 'a') as fh:
    print(f'author={author}', file=fh)

print(author)
