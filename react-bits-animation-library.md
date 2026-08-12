# React Bits Animation Library Guide

> React Bits 动效组件库使用指南


**TL;DR —** Copy-paste 140+ free, customizable React animation components (text, backgrounds, UI, effects) with JS/TS + CSS/Tailwind variants.


| 字段 | 内容 |
| --- | --- |
| 原始技能名 | `liang 动效库` |
| 原始描述 | React Bits 动效组件库使用指南。React Bits 是目前最大、最具创意的 React 动画组件开源库，包含 140+ 免费、可定制的动画组件，覆盖 Text Animations（文字动画）、Animations（通用动画）、Components（UI 组件）、Backgrounds（背景动画）四大类，每个组件提供 JS-CSS / JS-TW / TS-CSS / TS-TW 四种变体。当用户在 React/Next.js 等项目中需要文字动效、背景动画、悬浮/进场动画、滚动揭示、粒子/渐变背景、光标特效等视觉动效时使用本技能。 |
| 来源文件 | `liang-dongxiao-ku\SKILL.md` |

---


## 技能正文 / Skill Body


# liang 动效库 · React Bits 使用指南

React Bits（https://reactbits.dev）是目前最大、最具创意的**开源 React 动画组件库**：140+ 个免费、可定制的动画组件，复制即用，可与任意现代 React 项目集成。每个组件都提供 4 种技术变体，适配不同工程栈：

- **JS-CSS** — JavaScript + 原生 CSS
- **JS-TW** — JavaScript + Tailwind CSS
- **TS-CSS** — TypeScript + 原生 CSS
- **TS-TW** — TypeScript + Tailwind CSS

## 何时使用

- 需要文字进场动画（逐字/逐词模糊、渐显、打字机、渐变流转等）
- 需要背景动画（渐变网格、粒子、光斑、噪声、流体等）
- 需要通用 UI 动画（卡片进场、滚动揭示、悬浮、3D 倾斜、磁性按钮等）
- 需要为落地页 / 仪表盘 / 作品集增加“高级感”动效，但不想从零手写 keyframes

**不要用它**：纯后端逻辑、无视觉表现力的功能；需要强交互状态管理（那应该用完整组件库如 shadcn/ui）。

## 四大组件分类

| 分类 | 典型用途 | 代表性组件（示例，具体以官网为准） |
|------|----------|-----------------------------------|
| **Text Animations** | Hero 标题、标语的逐字/逐词动效 | BlurText、FadeContent、AnimatedContent、DecodingText、GlitchText、ScrollFloat、SplitText、ShinyText、CountUp、RotatingText、Typewriter |
| **Animations** | 通用进场/交互动画 | Aurora、BlurText、Flyout、Magnet、DecayCard、TiltedCard、SvgMaskEffect、RollingGallery、LetterSwapForward |
| **Components** | 可复用 UI 动效件 | SpotlightCard、GlareCard、Carousel、ExpandableCard、AnimatedModal、Crosshair、Gamepad、Toggle、ShapeBlur |
| **Backgrounds** | 整页/区块背景动效 | GradientMesh、Particles、Lightning、Grid/MeshGradient、Aurora、ShapeBlur、Dither、Threads、SquareGrid |

> ⚠️ 上面的组件名是 React Bits 中常见/代表性的，库在持续增长。实现时请以官网当前组件名为准（见下文“获取准确代码”）。

## 安装方式

React Bits 通过 **jsrepo** 与 **shadcn** 两种 CLI 分发，也可以手动复制代码。

### 方式 A：shadcn CLI（推荐，若项目已用 shadcn/ui）

```bash
# 添加单个组件（组件名 + 变体后缀：-JS-CSS / -JS-TW / -TS-CSS / -TS-TW）
npx shadcn@latest add @react-bits/BlurText-TS-TW
npx shadcn@latest add @react-bits/Aurora-JS-CSS
```

### 方式 B：jsrepo CLI（任意 React 项目）

```bash
# 安装 jsrepo（一次）
npm install -g jsrepo

# 添加组件到项目（默认放入 ./components/react-bits）
npx jsrepo add davidhdev/react-bits --filter "BlurText" --ts --tailwind
```

### 方式 C：手动复制（最通用）

1. 打开 https://reactbits.dev ，进入目标组件页。
2. 选择技术变体（JS/TS × CSS/Tailwind）。
3. 复制页面上的完整源码，粘贴到项目（如 `src/components/react-bits/<Name>.tsx`）。
4. 按组件页的“Dependencies / Install”提示补齐依赖（多为 `framer-motion` 或纯 CSS）。

## 获取准确代码（强烈建议）

组件 API、props、依赖会随版本变化。**实际生成代码前，优先从官网拿当前版本源码**，不要凭记忆硬编码：

- 官网首页/分类页：https://reactbits.dev
- 组件页通常带“Copy”按钮和 CLI 命令，直接复制最稳妥。
- 若需离线参考，本仓库的组件源码在 `src/components/...`（但本技能不内置源码，请以上述官方渠道为准）。

## 使用示例（模式参考，落地请校验 props）

```tsx
// TS-TW 变体示意：BlurredText 逐字模糊进场
import { BlurText } from "@/components/react-bits/BlurText";

export function Hero() {
  return (
    <BlurText
      text="为界面注入动效灵魂"
      delay={150}
      animateBy="words"
      direction="up"
      className="text-4xl font-bold"
    />
  );
}
```

```tsx
// 背景渐变网格（Aurora / GradientMesh 类组件通常作为绝对定位层）
import { Aurora } from "@/components/react-bits/Aurora";

export function Section() {
  return (
    <section className="relative overflow-hidden">
      <Aurora className="absolute inset-0 -z-10" />
      <div className="relative">...</div>
    </section>
  );
}
```

## 最佳实践与注意点

- **动效时长**：UI 动效建议 150–300ms；过长会显得拖沓。尊重 `prefers-reduced-motion`（很多组件自带，自定义时务必加）。
- **性能**：背景类组件（粒子/渐变网格）开销较大，注意 `will-change` 与离屏节流；移动端酌情降级。
- **Tailwind 变体依赖**：使用 `-TW` 变体需项目已配置 Tailwind；否则选 `-CSS` 变体。
- **依赖**：部分组件依赖 `framer-motion`，按组件页提示安装，避免漏装导致运行时报错。
- **授权**：React Bits 采用 **MIT + Commons Clause**，个人与商业用途免费；但 Commons Clause 禁止将其作为托管服务转售，普通产品集成不受影响。
- **生态端口**：Vue 用 vue-bits.dev，Svelte 用 sveltebits.xyz（非 React 项目请换对应端口）。

## 辅助创作工具（免费）

React Bits 还提供在线工具，可导出代码/图片/视频：

- **Background Studio** — 预览并定制背景动画，导出视频/图片/代码
- **Shape Magic** — 形状内圆角，导出 SVG / React / clip-path 代码
- **Texture Lab** — 对图片/视频加 20+ 特效（噪声、抖动、ASCII 等）

地址：https://reactbits.dev/tools
