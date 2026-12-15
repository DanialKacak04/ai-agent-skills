# AI agent skills

The [skill index](INDEX.md) lists maintained skills and their entry points. The existing `ubuntu/` and `windows/` trees contain platform snapshots. Maintained skill source lives under `skills/`.

Install and run the reporting skill using its [operator guide](skills/professional-documentation/README.md).

## UI/UX Designer

Use [UI/UX Designer](skills/ui-ux-designer/SKILL.md) to plan and review product interfaces. It covers research synthesis, journeys and navigation, interaction and visual design, typography, responsive layouts, accessibility, design systems, dashboards, data visualization, and developer handoff. See the [requirement matrix](skills/ui-ux-designer/REQUIREMENTS.md) for coverage and synthetic validation.

### Install for all Codex projects

From the root of your checkout, run these commands in a POSIX shell. If you already have a registration named `ui-ux-designer`, inspect it and reuse the existing link when it resolves to this same checkout.

```sh
mkdir -p "$HOME/.agents/skills"
skill_link="$HOME/.agents/skills/ui-ux-designer"
test ! -e "$skill_link" && test ! -L "$skill_link" &&
  ln -s "$PWD/skills/ui-ux-designer" "$skill_link"
```

Keep the checkout available at that location. The link follows changes to the repository source. If you move the checkout, update the link accordingly. On clients without symlink discovery, use the retained checkout directly by asking the client to read its `skills/ui-ux-designer/SKILL.md`. This fallback requires file access and works per prompt.

Open a fresh Codex chat in another project, select the skill from the picker or type `$ui-ux-designer`, and ask it to perform a design task. Automatic selection is enabled for relevant requests. See the [Codex skill guide](https://learn.chatgpt.com/docs/build-skills) for current discovery paths and client support.

- `Use $ui-ux-designer to review this onboarding flow for barriers and prioritize fixes.`
- `Use $ui-ux-designer to specify a responsive appointment list, including empty and error states.`
- `Use $ui-ux-designer to turn these component variants into semantic tokens and migration checks.`

The instructions and Markdown template are independent of platform, framework, and design tool. Rendering, device inspection, and assistive-technology testing require a runnable artifact and compatible tools. Global discovery applies to the host where the link is installed. A Windows-native or hosted session can have a different filesystem and discovery configuration.
