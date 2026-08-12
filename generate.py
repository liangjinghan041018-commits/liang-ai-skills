#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Package each liang skill's SKILL.md into a clean, well-named markdown file."""
import os, re, textwrap

SRC_ROOT = "C:/Users/Administrator/.workbuddy/skills"
OUT_ROOT = "C:/Users/Administrator/WorkBuddy/2026-08-12-17-36-15/liang-skills-md"

# (skill dir, skill file path, output filename, English title, Chinese subtitle, one-line TL;DR)
SKILLS = [
    ("liang-ui-skill", "SKILL.md", "high-craft-web-ui-skill.md",
     "High-Craft Web UI Skill",
     "高质感网页界面构建技能",
     "Build never-cheap, premium web interfaces — brand surfaces, dashboards, admin consoles and commerce pages, with an anti-slop craft checklist."),
    ("liang-dongxiao-ku", "SKILL.md", "react-bits-animation-library.md",
     "React Bits Animation Library Guide",
     "React Bits 动效组件库使用指南",
     "Copy-paste 140+ free, customizable React animation components (text, backgrounds, UI, effects) with JS/TS + CSS/Tailwind variants."),
    ("liang-biancheng", "SKILL.md", "superpowers-coding-workflow-zh.md",
     "Superpowers Coding Workflow (Chinese)",
     "Superpowers 中文版编程工作流总入口",
     "The Chinese edition of the Superpowers workflow: brainstorming, TDD, systematic debugging, code review and git discipline as dispatched sub-skills."),
    ("liang-ui-sheji", "SKILL.md", "ui-ux-design-intelligence.md",
     "UI/UX Design Intelligence",
     "UI/UX 设计智能库",
     "A searchable design database — 84 styles, 192 palettes, 74 font pairings, 98 UX rules and 25 chart types across 22 tech stacks."),
    ("liang-dianyinggan", "SKILL.md", "cinematic-realism-prompt-guide.md",
     "Cinematic Realism Prompt Guide (造梦师)",
     "造梦师 · 电影感真实感提示词指南",
     "Turn a brief idea into production-ready English prompts for physically believable cinematic stills and video keyframes."),
    ("liang-director", "SKILL.md", "seedance-2-director-guide.md",
     "Seedance 2.0 Director Guide",
     "Seedance 2.0 导演指南",
     "Agent-directed Seedance 2.0 video workflow: prompts, first/last frame, dialogue, lip-sync, IP-safe rewrites and API/pricing across providers."),
    ("liang-paper-collage-video", "skills/make-paper-collage-video/SKILL.md", "paper-collage-remotion-video.md",
     "Paper-Collage Remotion Video",
     "纸片拼贴 Remotion 动画制作技能",
     "Plan and productize editable paper-cutout / collage videos in Remotion with layer-complete planning, looping strips and local delivery."),
    ("liang-tishici", "SKILL.md", "chinese-image-prompt-director.md",
     "Chinese Image Prompt Director",
     "中文图片提示词导演",
     "From a reference image, short brief or character concept, generate medium-density, directly-usable Chinese image-generation prompts."),
]

FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.DOTALL)

def parse_frontmatter(text):
    m = FM_RE.match(text)
    if not m:
        return {}, text
    fm = {}
    body = text[m.end():]
    block = m.group(1)
    cur_key = None
    cur_val = []
    for line in block.split("\n"):
        key_m = re.match(r'^([A-Za-z0-9_\-]+):\s*(.*)$', line)
        if key_m and not line.startswith(" "):
            if cur_key is not None:
                fm[cur_key] = "\n".join(cur_val).strip()
            cur_key = key_m.group(1)
            cur_val = [key_m.group(2)]
        else:
            if cur_key is not None:
                cur_val.append(line)
    if cur_key is not None:
        fm[cur_key] = "\n".join(cur_val).strip()
    # clean quotes / collapse folded newlines for scalar display
    for k in list(fm.keys()):
        v = fm[k]
        v = v.strip().strip("'\"")
        fm[k] = re.sub(r"\s*\n\s*", " ", v).strip()
    return fm, body

def build_md(src_path, out_name, en_title, zh_sub, tldr):
    with open(src_path, "r", encoding="utf-8") as f:
        raw = f.read()
    fm, body = parse_frontmatter(raw)
    name = fm.get("name", "")
    version = fm.get("version", "")
    license_ = fm.get("license", fm.get("License", ""))
    desc = fm.get("description", "").replace("\n", " ").strip()
    tags = fm.get("tags", "")
    out = []
    out.append(f"# {en_title}\n")
    out.append(f"> {zh_sub}\n")
    out.append("")
    out.append(f"**TL;DR —** {tldr}\n")
    out.append("")
    # metadata table
    out.append("| 字段 | 内容 |")
    out.append("| --- | --- |")
    out.append(f"| 原始技能名 | `{name}` |")
    if version:
        out.append(f"| 版本 | {version} |")
    if license_:
        out.append(f"| 许可证 | {license_} |")
    if desc:
        out.append(f"| 原始描述 | {desc} |")
    if tags:
        out.append(f"| 标签 | {tags} |")
    out.append(f"| 来源文件 | `{os.path.relpath(src_path, SRC_ROOT)}` |")
    out.append("")
    out.append("---\n")
    out.append("")
    out.append("## 技能正文 / Skill Body\n")
    out.append("")
    out.append(body.rstrip() + "\n")
    out_path = os.path.join(OUT_ROOT, out_name)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    return out_path, len("\n".join(out))

def main():
    os.makedirs(OUT_ROOT, exist_ok=True)
    results = []
    for d, rel, out, en, zh, tldr in SKILLS:
        src = os.path.join(SRC_ROOT, d, rel)
        p, size = build_md(src, out, en, zh, tldr)
        results.append((out, size, src))
    # build README index
    readme = []
    readme.append("# liang AI Skills — Markdown 封装合集\n")
    readme.append("> 把 8 个 liang 系列 AI 技能（SKILL.md）统一封装成易读、易引用的 Markdown 文档，便于分享与检索。\n")
    readme.append("")
    readme.append("| 文件 | 英文标题 | 中文说明 |")
    readme.append("| --- | --- | --- |")
    zh_map = {
        "high-craft-web-ui-skill.md": "高质感网页界面构建",
        "react-bits-animation-library.md": "React Bits 动效组件库",
        "superpowers-coding-workflow-zh.md": "Superpowers 中文版编程工作流",
        "ui-ux-design-intelligence.md": "UI/UX 设计智能库",
        "cinematic-realism-prompt-guide.md": "造梦师·电影感提示词指南",
        "seedance-2-director-guide.md": "Seedance 2.0 导演指南",
        "paper-collage-remotion-video.md": "纸片拼贴 Remotion 动画",
        "chinese-image-prompt-director.md": "中文图片提示词导演",
    }
    for d, rel, out, en, zh, tldr in SKILLS:
        readme.append(f"| [{out}]({out}) | {en} | {zh_map.get(out,'')} |")
    readme.append("")
    readme.append("## 说明\n")
    readme.append("- 每个文件 = 一个技能，内容为对应 `SKILL.md` 的正文（已保留原始指令与版权声明）。")
    readme.append("- 部分技能在原始目录中还有 `references/`、`scripts/`、`assets/` 等附属资源，本合集只封装核心 `SKILL.md`。")
    readme.append("- 许可证以各文件内标注为准（如 MIT、CC-BY-NC-4.0 等），转载请保留原作者署名。")
    readme.append("")
    with open(os.path.join(OUT_ROOT, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(readme))
    print("Generated files:")
    for out, size, src in results:
        print(f"  {out:42s} {size:7d} bytes  <- {src}")
    print(f"  README.md")

if __name__ == "__main__":
    main()
