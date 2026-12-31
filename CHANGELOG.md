# Release notes

<!-- do not remove -->

## 0.2.65

### Bug Fixes

- Send import filters in Rustygate's new message format ([#283](https://github.com/AnswerDotAI/dialoghelper/pull/283)), thanks to [@jph00](https://github.com/jph00)


## 0.2.64

### Breaking Changes

- Address dialogs by name when running cells and prompts ([#282](https://github.com/AnswerDotAI/dialoghelper/pull/282)), thanks to [@jph00](https://github.com/jph00)


## 0.2.63

### Bug Fixes

- Render newly inserted Mermaid diagrams without rescanning the page ([#281](https://github.com/AnswerDotAI/dialoghelper/pull/281)), thanks to [@jph00](https://github.com/jph00)


## 0.2.62

### Bug Fixes

- Preserve exported names and aliases when importing Gists ([#280](https://github.com/AnswerDotAI/dialoghelper/pull/280)), thanks to [@jph00](https://github.com/jph00)


## 0.2.61

### Bug Fixes

- Avoid rewriting unchanged messages and preserve final newlines ([#279](https://github.com/AnswerDotAI/dialoghelper/pull/279)), thanks to [@jph00](https://github.com/jph00)


## 0.2.60

### Bug Fixes

- Preserve message lines during edits ([#278](https://github.com/AnswerDotAI/dialoghelper/pull/278)), thanks to [@jph00](https://github.com/jph00)


## 0.2.59

### Bug Fixes

- Include truncation markers in find_msgs and view_dlg preview limits ([#277](https://github.com/AnswerDotAI/dialoghelper/pull/277)), thanks to [@jph00](https://github.com/jph00)


## 0.2.58

### New Features

- Remove IPython dependency ([#276](https://github.com/AnswerDotAI/dialoghelper/pull/276)), thanks to [@jph00](https://github.com/jph00)


## 0.2.57

### New Features

- Add protect_app with Solveit instance-role access control and lazy PIL import in capture ([#275](https://github.com/AnswerDotAI/dialoghelper/pull/275)), thanks to [@jph00](https://github.com/jph00)


## 0.2.56

### New Features

- Trim dependencies, retire bootstrap extension, and harden solve_auth ([#274](https://github.com/AnswerDotAI/dialoghelper/pull/274)), thanks to [@jph00](https://github.com/jph00)


## 0.2.55

### New Features

- Remove unused toolslm dependency ([#272](https://github.com/AnswerDotAI/dialoghelper/pull/272)), thanks to [@jph00](https://github.com/jph00)
- Add rget/rpost/rpatch/rdelete helpers, `list_models`, and prompt functions ([#271](https://github.com/AnswerDotAI/dialoghelper/issues/271))



## 0.2.53

### New Features

- Delegate dialog path resolution to gateway, remove local path helpers and repointing, switch to JUPYGATE env vars, and update toggle API ([#269](https://github.com/AnswerDotAI/dialoghelper/issues/269))


## 0.2.52

### New Features

- Add `raw_outputs` option to `read_msg` and `read_msgid` to return raw Jupyter outputs and unformatted prompt replies ([#268](https://github.com/AnswerDotAI/dialoghelper/issues/268))


## 0.2.51

### New Features

- Add mode param to `run_prompt`, let tools=[] disable automatic tools, set `RUSTYGATE_KERNEL_PATH` on bootstrap ([#266](https://github.com/AnswerDotAI/dialoghelper/issues/266))


## 0.2.50

### New Features

- Move display repr/init patches to ipymini.term.display, wrap DisplayFormatter.format for prose marking ([#264](https://github.com/AnswerDotAI/dialoghelper/issues/264))


## 0.2.49

### New Features

- Use jupyasyncclient for rustygate CommTransport and JSON requests, drop local transport and `names_containing`, add jupyasyncclient dep ([#263](https://github.com/AnswerDotAI/dialoghelper/issues/263))


## 0.2.48

### New Features

- Move message selection, conversion, frontmatter and import logic to rustygate API routes; drop jupyasyncclient, fasttransport, pyyaml deps ([#262](https://github.com/AnswerDotAI/dialoghelper/issues/262))
- Add `refresh_dlg` to ask all browsers showing the dialog to re-render current messages and templates; bump rustygate dev dep to 0.1.32 ([#261](https://github.com/AnswerDotAI/dialoghelper/issues/261))
- Add `import_dlg` to copy messages between dialogs ([#221](https://github.com/AnswerDotAI/dialoghelper/pull/221)), thanks to [@ncoop57](https://github.com/ncoop57)


## 0.2.47

### New Features

- Add `add_msgs` for ordered batch inserts; batch msg edits and deletes into single cells requests with one combined change log note ([#260](https://github.com/AnswerDotAI/dialoghelper/issues/260))


## 0.2.46

### New Features

- Remove Channel websocket relay and websockets dep; switch fasthtml imports to fastcore.xml ([#257](https://github.com/AnswerDotAI/dialoghelper/issues/257))
