# git-scout

a fast dirty python script to hunt for leaked secrets (AWS keys, Discord tokens, database credentials) in public GitHub repositories.

built for bug bounty hunting and quick reconnaissance. It uses the GitHub search API to find commits containing high-entropy strings or common secret patterns.

## Usage

run it directly from your terminal:

```bash
python gitscout.py "YOUR_GITHUB_TOKEN"
```

## Options

arguments: 

`token`                 your github personal access token (required for API limits)

options: 

`-h --help`             show this help message and exit

`-q --query`            query to search for (default: "AKIA" for AWS keys)

`-l, --limit`           max number of results to fetch (default: 50)

## Example

```bash
$ python gitscout.py "ghp_xxxxxxxxxxxxxxxxxxxx" -q "discord.com/api/webhooks" -l 20

[*] locking in... Hunting for: discord.com/api/webhooks

[+] [REPO] user/test-repo
-> [MATCH] https://discord.com/api/webhooks/12345/abcdefg

[+] [REPO] anotheruser/discord-bot
-> [MATCH] https://discord.com/api/webhooks/98765/xyz...

[*] Sweep complete. Found 2 leaks.
```

## License

MIT
