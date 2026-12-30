# Yoinked skills

These are my adaptations of other people's skills. The ideas and most of the code are theirs. I rewrote the instructions to fit the rest of this repository, so report problems here and not to the original authors.

Each directory carries its upstream licence. Every `SKILL.md` here has been rewritten, and modified scripts say so at the top.

| Skill | Source | Commit | Licence |
|---|---|---|---|
| [retro](retro/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/retro) | `558baad362af1352fb24c7998d758ba15ed8d581` | [MIT](retro/LICENSE) |
| [wayfinder](wayfinder/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/wayfinder) | `558baad362af1352fb24c7998d758ba15ed8d581` | [MIT](wayfinder/LICENSE) |
| [wizard](wizard/SKILL.md) | [mattpocock/skills](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/wizard) | `558baad362af1352fb24c7998d758ba15ed8d581` | [MIT](wizard/LICENSE) |
| [librarian](librarian/SKILL.md) | [mitsuhiko/agent-stuff](https://github.com/mitsuhiko/agent-stuff/tree/0865c849befd2021490679f96a8dee58c84ac857/skills/librarian) | `0865c849befd2021490679f96a8dee58c84ac857` | [Apache-2.0](librarian/LICENSE) |
| [summarize](summarize/SKILL.md) | [mitsuhiko/agent-stuff](https://github.com/mitsuhiko/agent-stuff/tree/0865c849befd2021490679f96a8dee58c84ac857/skills/summarize) | `0865c849befd2021490679f96a8dee58c84ac857` | [Apache-2.0](summarize/LICENSE) |
| [web-browser](web-browser/SKILL.md) | [mitsuhiko/agent-stuff](https://github.com/mitsuhiko/agent-stuff/tree/0865c849befd2021490679f96a8dee58c84ac857/skills/web-browser) | `0865c849befd2021490679f96a8dee58c84ac857` | [Apache-2.0](web-browser/LICENSE), with an [MIT notice](web-browser/NOTICE) for Mario Zechner's browser tools |

## What changed

- **retro** uses this repository's guidance on skills and project instructions. It returns proposals and changes nothing until the user chooses. The agent can now load it, but only when the user asks for a retrospective. The Codex metadata file is gone.
- **wayfinder** keeps its map in local Markdown files unless the user asks for an issue tracker, and needs no setup command. Interviews, research and decision records use this repository's skills. The agent can now load it, but only when the user asks. The Codex metadata file is gone.
- **wizard** has shorter instructions, with added checks that the env file is ignored by git and that no secret is printed while scoping. `template.sh` is unchanged. The Codex metadata file is gone.
- **librarian** rejects repository arguments containing `.`, `..` or `.git` as a path component. Upstream let `..` reach directories outside the cache. The script also stops when it can't parse the argument.
- **summarize** takes its model from `--model` or `SUMMARIZE_MODEL` and otherwise uses Pi's default, where upstream fixed one model. It passes the document over standard input, because long documents exceeded Linux's argument limit. It installs the Word, PowerPoint and Excel converters along with the PDF one. If summarizing fails, it prints the path of the converted file.
- **web-browser** no longer has the `--profile` option, which copied the user's Chrome profile with its cookies. Headless starts open a blank tab, because Playwright's headless shell starts without one and every page command failed. The lockfile moves `ws` from 8.19.0 to 8.23.4 to pick up security fixes. The instructions now cover installation and what stays on disk.
