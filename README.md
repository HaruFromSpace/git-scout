# git-scout

A small Python script that searches public code on GitHub for a pattern, such as the `AKIA` prefix of AWS keys or Discord webhook URLs, and lists the files where it shows up.

I wrote it to learn the GitHub search API and to look for accidentally published credentials during bug bounty recon. It doesn't verify anything: every result is a file worth a closer look, not a confirmed leak.

## Usage

Set your GitHub token once, then search:

```bash
export GITHUB_TOKEN=ghp_your_token
python gitscout.py -q "discord.com/api/webhooks" -l 20
```

Passing the token as the first argument still works, but it ends up in your shell history, so the environment variable is safer.

## Options

| Option | What it does | Default |
| --- | --- | --- |
| `token` | GitHub personal access token | `GITHUB_TOKEN` |
| `-q`, `--query` | text to search for | `AKIA` |
| `-l`, `--limit` | how many results to show (up to 100) | 50 |

## Example

```
$ python gitscout.py -q "discord.com/api/webhooks" -l 2
[*] locking in... Hunting for: discord.com/api/webhooks

[+] [REPO] user/test-repo
 -> [MATCH] https://github.com/user/test-repo/blob/main/bot.py

[+] [REPO] anotheruser/discord-bot
 -> [MATCH] https://github.com/anotheruser/discord-bot/blob/main/config.js

[*] Sweep complete. 2 matching files to review.
```

## Use it responsibly

If you find a real credential, tell the owner (open an issue without pasting the secret, or use the project's security contact) and never use it. GitHub also scans for many secret types itself and alerts the provider.

## License

MIT
