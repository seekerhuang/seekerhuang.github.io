import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen


REPOSITORIES = (
    'seekerhuang/HintFork',
    'seekerhuang/HarMA',
    'fuxiangzhai/FoLA',
    'fuxiangzhai/PlayCompass',
)

results = Path('results')
results.mkdir(exist_ok=True)
headers = {
    'Accept': 'application/json',
    'User-Agent': 'personal-page-stats',
}
failed = []
for repository in REPOSITORIES:
    try:
        request = Request('https://img.shields.io/github/stars/' + repository + '.json', headers=headers)
        with urlopen(request, timeout=30) as response:
            data = json.load(response)
        stars = data['message']
        if not isinstance(stars, str) or not re.fullmatch(r'\d+(?:\.\d+)?[kMGT]?', stars):
            raise ValueError('Invalid GitHub star count')
        if stars.isdigit():
            stars = int(stars)
        owner, name = repository.split('/')
        output = {
            'repository': repository,
            'stars': stars,
            'updated': datetime.now(timezone.utc).isoformat(),
        }
        (results / f'github_stars_{owner}_{name}.json').write_text(
            json.dumps(output), encoding='utf-8'
        )
        print(f'{repository}: {stars} stars')
    except (OSError, ValueError, KeyError) as error:
        print(f'Failed to collect {repository}: {error}', file=sys.stderr)
        failed.append(repository)

if failed:
    sys.exit(1)
