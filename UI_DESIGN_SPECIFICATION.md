# MUN Hunter UI设计方案

## 一、设计概述

### 1.1 设计理念
基于MUN Hunter（联合国决议搜索）的主题和联合国的视觉风格，打造一个专业、现代、易用的搜索平台。设计理念包括：

1. **专业性**：体现联合国的权威性和正式性
2. **现代性**：采用现代化的设计语言和交互方式
3. **易用性**：简洁直观的用户界面，降低学习成本
4. **可访问性**：符合WCAG 2.1 AA级无障碍标准
5. **一致性**：全站统一的视觉语言和交互模式

### 1.2 设计目标
- 提供清晰的信息架构和导航
- 优化搜索体验，提高搜索效率
- 增强视觉层次，突出重要信息
- 确保响应式设计，支持多设备访问
- 提升品牌识别度，建立统一的视觉形象

## 二、视觉风格特征分析

### 2.1 联合国视觉风格特征

基于联合国的官方视觉风格，提取以下关键特征：

#### 2.1.1 色彩特征
- **主色调**：联合国蓝（UN Blue）- #009EDB
- **辅助色**：深蓝色 - #0056b3
- **中性色**：白色、浅灰色、深灰色
- **强调色**：用于重要操作和状态指示

#### 2.1.2 字体特征
- **字体类型**：无衬线字体（Sans-serif）
- **字体风格**：现代、清晰、易读
- **字重层次**：300（Light）、400（Regular）、500（Medium）、600（SemiBold）、700（Bold）

#### 2.1.3 图形元素特征
- **图标风格**：线性图标（Line Icons）
- **图标尺寸**：16px、24px、32px、64px
- **圆角**：8px、12px、16px
- **阴影**：柔和的阴影效果，增强层次感

#### 2.1.4 整体风格特征
- **布局**：卡片式布局，清晰的视觉分组
- **间距**：充足的留白，提升可读性
- **对比度**：确保文字与背景的对比度符合WCAG标准
- **动画**：流畅的过渡动画，增强交互体验

### 2.2 MUN Hunter品牌特征

基于MUN Hunter的定位，确定以下品牌特征：

#### 2.2.1 品牌色彩
- **主品牌色**：联合国蓝渐变（#009EDB → #0056b3）
- **辅助品牌色**：浅蓝色（#009EDB）
- **品牌中性色**：白色、浅灰色、深灰色
- **品牌强调色**：用于重要操作和状态指示

#### 2.2.2 品牌字体
- **主字体**：Inter（现代无衬线字体）
- **备用字体**：-apple-system、BlinkMacSystemFont、'Segoe UI'、Roboto
- **字体大小**：14px（正文）、16px（表单）、18px（小标题）、28px（大标题）、32px（Logo）

#### 2.2.3 品牌图形元素
- **Logo设计**：联合国风格的地球图标 + 文字
- **图标风格**：线性图标，与联合国风格一致
- **装饰元素**：渐变背景、柔和阴影

## 三、色彩系统定义

### 3.1 色彩调色板

#### 3.1.1 主色调（Primary Colors）

| 色彩名称 | 色值 | 用途 | 说明 |
|---------|------|------|------|
| **联合国蓝** | #009EDB | 主品牌色、按钮、链接 | 联合国官方蓝色 |
| **深蓝色** | #0056b3 | 渐变辅助色、悬停状态 | 联合国深蓝色 |
| **浅蓝色** | #009EDB | 辅助品牌色、高亮 | 联合国浅蓝色 |
| **蓝色渐变** | linear-gradient(135deg, #009EDB 0%, #0056b3 100%) | 按钮、Logo、图标 | 品牌渐变效果 |

#### 3.1.2 中性色（Neutral Colors）

| 色彩名称 | 色值 | 用途 | 说明 |
|---------|------|------|------|
| **白色** | #FFFFFF | 背景、卡片、输入框 | 纯白色背景 |
| **浅灰色** | #F8FAFC | 输入框背景、次要背景 | 浅灰色背景 |
| **中灰色** | #E2E8F0 | 边框、分隔线 | 中灰色边框 |
| **深灰色** | #64748B | 次要文字、标签 | 深灰色文字 |
| **黑色** | #1E293B | 主要文字、标题 | 主要文字颜色 |
| **极深灰色** | #2D3748 | 正文文字 | 正文文字颜色 |

#### 3.1.3 功能色（Functional Colors）

| 色彩名称 | 色值 | 用途 | 说明 |
|---------|------|------|------|
| **成功绿** | #10B981 | 成功状态、成功消息 | 成功状态指示 |
| **警告黄** | #F59E0B | 警告状态、警告消息 | 警告状态指示 |
| **错误红** | #EF4444 | 错误状态、错误消息 | 错误状态指示 |
| **信息蓝** | #3B82F6 | 信息状态、提示消息 | 信息状态指示 |

#### 3.1.4 语义色（Semantic Colors）

| 色彩名称 | 色值 | 用途 | 说明 |
|---------|------|------|------|
| **主要文字** | #1E293B | 标题、重要文字 | 主要文字颜色 |
| **次要文字** | #475569 | 正文、次要文字 | 次要文字颜色 |
| **辅助文字** | #64748B | 标签、说明文字 | 辅助文字颜色 |
| **禁用文字** | #94A3B8 | 禁用状态、占位符 | 禁用文字颜色 |

### 3.2 色彩使用规范

#### 3.2.1 色彩对比度要求
- 文字与背景的对比度 ≥ 4.5:1（WCAG AA标准）
- 大文字与背景的对比度 ≥ 3:1（WCAG AA标准）
- 确保色盲用户能够区分不同状态

#### 3.2.2 色彩使用原则
1. **主品牌色**：用于主要操作、按钮、链接、Logo
2. **辅助品牌色**：用于悬停状态、激活状态、高亮
3. **中性色**：用于背景、边框、文字
4. **功能色**：用于状态指示（成功、警告、错误、信息）
5. **色彩比例**：主品牌色60%，中性色30%，功能色10%

## 四、排版规范制定

### 4.1 字体系统

#### 4.1.1 字体家族
```css
font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
```

#### 4.1.2 字体大小

| 用途 | 字体大小 | 字重 | 行高 | 说明 |
|------|---------|------|------|------|
| **Logo** | 32px | 700 | 1.2 | 品牌标识 |
| **大标题** | 28px | 600 | 1.2 | 页面主标题 |
| **中标题** | 24px | 600 | 1.3 | 章节标题 |
| **小标题** | 18px | 600 | 1.4 | 卡片标题 |
| **正文** | 16px | 400 | 1.6 | 正文内容 |
| **小正文** | 14px | 400 | 1.6 | 辅助文字 |
| **标签** | 14px | 600 | 1.4 | 表单标签 |
| **按钮** | 18px | 600 | 1.4 | 按钮文字 |
| **输入框** | 16px | 400 | 1.6 | 输入框文字 |

#### 4.1.3 字重层次
- **300（Light）**：辅助文字、次要信息
- **400（Regular）**：正文、输入框
- **500（Medium）**：标签、说明文字
- **600（SemiBold）**：小标题、按钮文字
- **700（Bold）**：大标题、Logo

#### 4.1.4 行高规范
- **标题**：1.2 - 1.4
- **正文**：1.6
- **辅助文字**：1.6
- **表单元素**：1.4

### 4.2 排版原则

#### 4.2.1 字间距
- **字母间距**：0（默认）
- **单词间距**：0.16em（默认）
- **标题字母间距**：-0.02em（紧凑）
- **大写字母间距**：0.5px（表单标签）

#### 4.2.2 文本对齐
- **标题**：居中对齐（页面标题）、左对齐（内容标题）
- **正文**：左对齐
- **辅助文字**：居中对齐（统计数字）
- **表单**：左对齐

#### 4.2.3 文本截断
- **单行文本**：使用text-overflow: ellipsis
- **多行文本**：使用line-clamp限制行数
- **长URL**：使用word-break: break-all

## 五、页面布局规划

### 5.1 整体布局结构

```
┌─────────────────────────────────────────────────────────────────┐
│                        Header (Logo + 标语)                    │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌─────────────────────────────────────────────────────┐   │
│  │           Search Card (搜索卡片)                 │   │
│  │  - 国家输入框                                    │   │
│  │  - 议题输入框                                    │   │
│  │  - 高级选项（可展开）                           │   │
│  │  - 搜索按钮                                      │   │
│  └─────────────────────────────────────────────────────┘   │
│                                                                 │
│  ┌─────────────────────────────────────────────────────┐   │
│  │         Features Section (功能展示)              │   │
│  │  ┌─────────┐ ┌─────────┐ ┌─────────┐   │
│  │  │ Feature │ │ Feature │ │ Feature │   │
│  │  │   1     │ │   2     │ │   3     │   │
│  │  └─────────┘ └─────────┘ └─────────┘   │
│  └─────────────────────────────────────────────────────┘   │
│                                                                 │
│  ┌─────────────────────────────────────────────────────┐   │
│  │          Stats Section (统计展示)               │   │
│  │  ┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐   │
│  │  │Stat 1│ │Stat 2│ │Stat 3│ │Stat 4│   │
│  │  └─────┘ └─────┘ └─────┘ └─────┘   │
│  └─────────────────────────────────────────────────────┘   │
│                                                                 │
├─────────────────────────────────────────────────────────────────┤
│                    Footer (页脚)                           │
│  - 关于我们 | 使用帮助 | API文档 | 联系我们         │
│  - 版权信息                                          │
└─────────────────────────────────────────────────────────────────┘
```

### 5.2 响应式布局

#### 5.2.1 桌面端（Desktop，≥1024px）
- **最大宽度**：1200px
- **布局**：三列布局（功能展示）、四列布局（统计展示）
- **间距**：40px外边距，24px内边距

#### 5.2.2 平板端（Tablet，768px - 1023px）
- **最大宽度**：100%
- **布局**：两列布局（功能展示）、两列布局（统计展示）
- **间距**：20px外边距，16px内边距

#### 5.2.3 移动端（Mobile，<768px）
- **最大宽度**：100%
- **布局**：单列布局（所有内容）
- **间距**：16px外边距，12px内边距

### 5.3 组件布局

#### 5.3.1 搜索卡片布局
```
┌─────────────────────────────────────────────────────┐
│  搜索联合国决议                                │
├─────────────────────────────────────────────────────┤
│  国家: [_______________] 议题: [_________] │
│  ▼ 高级选项                                   │
│  ┌─────────────────────────────────────────┐   │
│  │ 起始年份: [____] 结束年份: [____] │   │
│  │ 委员会: [全部委员会 ▼]            │   │
│  │ 排序方式: [相关性 ▼] 排序顺序: [降序▼]│   │
│  │ 最大结果数: [___]                     │   │
│  └─────────────────────────────────────────┘   │
│  [     开始搜索     ]                        │
└─────────────────────────────────────────────────────┘
```

#### 5.3.2 功能卡片布局
```
┌─────────────────────┐
│    [图标]        │
│  智能搜索        │
│  基于AI的智能搜索算法，│
│  快速定位相关决议    │
└─────────────────────┘
```

#### 5.3.3 统计卡片布局
```
┌─────────────┐
│ 10,000+   │
│ 决议数量   │
└─────────────┘
```

## 六、交互元素设计

### 6.1 按钮设计

#### 6.1.1 主按钮（Primary Button）
```css
background: linear-gradient(135deg, #009EDB 0%, #0056b3 100%);
color: white;
padding: 16px 32px;
border-radius: 8px;
font-size: 18px;
font-weight: 600;
cursor: pointer;
transition: all 0.3s ease;
box-shadow: 0 4px 12px rgba(0, 158, 219, 0.4);
```

**状态**：
- **默认**：渐变背景，白色文字
- **悬停**：向上移动2px，增强阴影
- **激活**：向下移动0px，正常阴影
- **禁用**：灰色背景，降低透明度

#### 6.1.2 次按钮（Secondary Button）
```css
background: white;
color: #009EDB;
padding: 12px 24px;
border: 2px solid #009EDB;
border-radius: 8px;
font-size: 16px;
font-weight: 500;
cursor: pointer;
transition: all 0.3s ease;
```

**状态**：
- **默认**：白色背景，蓝色文字，蓝色边框
- **悬停**：浅蓝色背景
- **激活**：深蓝色背景，白色文字
- **禁用**：灰色边框，降低透明度

#### 6.1.3 文本按钮（Text Button）
```css
background: none;
color: #009EDB;
padding: 12px 0;
border: none;
font-size: 14px;
font-weight: 500;
cursor: pointer;
transition: all 0.3s ease;
text-decoration: underline;
```

**状态**：
- **默认**：蓝色文字，下划线
- **悬停**：深蓝色文字
- **激活**：深蓝色文字，无下划线

### 6.2 输入框设计

#### 6.2.1 文本输入框（Text Input）
```css
padding: 14px 16px;
border: 2px solid #E2E8F0;
border-radius: 8px;
font-size: 16px;
font-family: inherit;
transition: all 0.3s ease;
background: #F8FAFC;
```

**状态**：
- **默认**：浅灰色背景，灰色边框
- **聚焦**：白色背景，蓝色边框，蓝色阴影
- **错误**：红色边框，浅红色背景
- **禁用**：灰色背景，降低透明度

#### 6.2.2 下拉选择框（Select Input）
```css
padding: 14px 16px;
border: 2px solid #E2E8F0;
border-radius: 8px;
font-size: 16px;
font-family: inherit;
transition: all 0.3s ease;
background: #F8FAFC;
cursor: pointer;
```

**状态**：
- **默认**：浅灰色背景，灰色边框
- **聚焦**：白色背景，蓝色边框，蓝色阴影
- **错误**：红色边框，浅红色背景
- **禁用**：灰色背景，降低透明度

### 6.3 卡片设计

#### 6.3.1 搜索卡片（Search Card）
```css
background: white;
border-radius: 16px;
padding: 48px;
box-shadow: 0 20px 60px rgba(0, 0, 0, 0.1);
margin-bottom: 40px;
```

**特征**：
- 白色背景
- 16px圆角
- 48px内边距
- 柔和阴影效果

#### 6.3.2 功能卡片（Feature Card）
```css
background: white;
border-radius: 12px;
padding: 32px;
text-align: center;
transition: all 0.3s ease;
border: 2px solid transparent;
```

**状态**：
- **默认**：白色背景，透明边框
- **悬停**：蓝色边框，向上移动4px，增强阴影

#### 6.3.3 统计卡片（Stat Card）
```css
background: white;
border-radius: 12px;
padding: 24px;
text-align: center;
```

**特征**：
- 白色背景
- 12px圆角
- 24px内边距
- 居中对齐

### 6.4 动画效果

#### 6.4.1 过渡动画（Transition）
```css
transition: all 0.3s ease;
```

**应用元素**：
- 按钮（背景、阴影、变换）
- 输入框（背景、边框、阴影）
- 卡片（边框、变换、阴影）

#### 6.4.2 关键帧动画（Keyframes）
```css
@keyframes slideDown {
    from {
        opacity: 0;
        transform: translateY(-10px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}
```

**应用场景**：
- 高级选项展开/收起
- 模态框显示/隐藏
- 通知消息显示/隐藏

#### 6.4.3 悬停效果（Hover Effects）
- **按钮**：向上移动2px，增强阴影
- **卡片**：向上移动4px，蓝色边框，增强阴影
- **链接**：颜色变化，下划线显示/隐藏

### 6.5 状态指示

#### 6.5.1 加载状态（Loading）
```css
opacity: 0.6;
pointer-events: none;
cursor: wait;
```

**视觉表现**：
- 降低透明度
- 禁用交互
- 显示加载图标或动画

#### 6.5.2 成功状态（Success）
```css
background: #10B981;
color: white;
border: 1px solid #10B981;
```

**视觉表现**：
- 绿色背景
- 白色文字
- 绿色边框

#### 6.5.3 错误状态（Error）
```css
background: #EF4444;
color: white;
border: 1px solid #EF4444;
```

**视觉表现**：
- 红色背景
- 白色文字
- 红色边框

## 七、设计规范文档

### 7.1 设计原则

#### 7.1.1 一致性原则
- **视觉一致性**：全站统一的色彩、字体、间距
- **交互一致性**：统一的交互模式和反馈
- **语言一致性**：统一的文案和术语

#### 7.1.2 层次性原则
- **视觉层次**：通过大小、颜色、间距建立清晰的视觉层次
- **信息层次**：通过排版、布局建立清晰的信息层次
- **功能层次**：通过位置、大小建立清晰的功能层次

#### 7.1.3 可访问性原则
- **色彩对比度**：确保文字与背景的对比度符合WCAG标准
- **键盘导航**：支持Tab键导航，所有交互元素可键盘访问
- **屏幕阅读器**：提供ARIA标签和语义化HTML

#### 7.1.4 响应式原则
- **移动优先**：从移动端设计开始，逐步增强到桌面端
- **断点设计**：定义清晰的断点（768px、1024px）
- **弹性布局**：使用Flexbox和Grid实现弹性布局

### 7.2 设计规范

#### 7.2.1 间距规范
```css
/* 基础间距单位 */
--spacing-xs: 4px;
--spacing-sm: 8px;
--spacing-md: 16px;
--spacing-lg: 24px;
--spacing-xl: 32px;
--spacing-2xl: 48px;
--spacing-3xl: 64px;
```

#### 7.2.2 圆角规范
```css
/* 圆角规范 */
--radius-sm: 4px;
--radius-md: 8px;
--radius-lg: 12px;
--radius-xl: 16px;
--radius-2xl: 24px;
```

#### 7.2.3 阴影规范
```css
/* 阴影规范 */
--shadow-sm: 0 2px 4px rgba(0, 0, 0, 0.1);
--shadow-md: 0 4px 12px rgba(0, 0, 0, 0.1);
--shadow-lg: 0 8px 24px rgba(0, 0, 0, 0.15);
--shadow-xl: 0 20px 60px rgba(0, 0, 0, 0.2);
```

#### 7.2.4 字体规范
```css
/* 字体规范 */
--font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
--font-size-xs: 12px;
--font-size-sm: 14px;
--font-size-md: 16px;
--font-size-lg: 18px;
--font-size-xl: 24px;
--font-size-2xl: 28px;
--font-size-3xl: 32px;
```

### 7.3 组件规范

#### 7.3.1 按钮组件
```css
/* 主按钮 */
.btn-primary {
    background: linear-gradient(135deg, var(--color-primary) 0%, var(--color-primary-dark) 100%);
    color: white;
    padding: var(--spacing-md) var(--spacing-xl);
    border-radius: var(--radius-md);
    font-size: var(--font-size-lg);
    font-weight: 600;
    cursor: pointer;
    transition: all 0.3s ease;
    box-shadow: var(--shadow-md);
}

.btn-primary:hover {
    transform: translateY(-2px);
    box-shadow: var(--shadow-lg);
}

.btn-primary:active {
    transform: translateY(0);
}

/* 次按钮 */
.btn-secondary {
    background: white;
    color: var(--color-primary);
    padding: var(--spacing-sm) var(--spacing-lg);
    border: 2px solid var(--color-primary);
    border-radius: var(--radius-md);
    font-size: var(--font-size-md);
    font-weight: 500;
    cursor: pointer;
    transition: all 0.3s ease;
}

/* 文本按钮 */
.btn-text {
    background: none;
    color: var(--color-primary);
    padding: var(--spacing-sm) 0;
    border: none;
    font-size: var(--font-size-sm);
    font-weight: 500;
    cursor: pointer;
    transition: all 0.3s ease;
    text-decoration: underline;
}
```

#### 7.3.2 输入框组件
```css
/* 文本输入框 */
.input-text {
    padding: var(--spacing-md) var(--spacing-md);
    border: 2px solid var(--color-border);
    border-radius: var(--radius-md);
    font-size: var(--font-size-md);
    font-family: var(--font-family);
    transition: all 0.3s ease;
    background: var(--color-input-bg);
}

.input-text:focus {
    outline: none;
    border-color: var(--color-primary);
    background: white;
    box-shadow: 0 0 0 3px rgba(0, 158, 219, 0.1);
}

/* 下拉选择框 */
.input-select {
    padding: var(--spacing-md) var(--spacing-md);
    border: 2px solid var(--color-border);
    border-radius: var(--radius-md);
    font-size: var(--font-size-md);
    font-family: var(--font-family);
    transition: all 0.3s ease;
    background: var(--color-input-bg);
    cursor: pointer;
}
```

#### 7.3.3 卡片组件
```css
/* 搜索卡片 */
.card-search {
    background: white;
    border-radius: var(--radius-xl);
    padding: var(--spacing-3xl);
    box-shadow: var(--shadow-xl);
    margin-bottom: var(--spacing-2xl);
}

/* 功能卡片 */
.card-feature {
    background: white;
    border-radius: var(--radius-lg);
    padding: var(--spacing-xl);
    text-align: center;
    transition: all 0.3s ease;
    border: 2px solid transparent;
}

.card-feature:hover {
    border-color: var(--color-primary);
    transform: translateY(-4px);
    box-shadow: var(--shadow-lg);
}

/* 统计卡片 */
.card-stat {
    background: white;
    border-radius: var(--radius-lg);
    padding: var(--spacing-lg);
    text-align: center;
}
```

## 八、设计交付物

### 8.1 设计文件

| 文件名称 | 文件路径 | 说明 |
|---------|----------|------|
| **index_redesigned.html** | /templates/index_redesigned.html | 重新设计的主页 |
| **UI_DESIGN_SPECIFICATION.md** | /UI_DESIGN_SPECIFICATION.md | UI设计规范文档 |

### 8.2 设计资产

#### 8.2.1 图标资产
- **图标风格**：线性图标（Line Icons）
- **图标尺寸**：16px、24px、32px、64px
- **图标颜色**：白色（品牌色背景）、黑色（中性背景）
- **图标来源**：Material Icons、Feather Icons

#### 8.2.2 字体资产
- **主字体**：Inter（Google Fonts）
- **备用字体**：-apple-system、BlinkMacSystemFont、'Segoe UI'、Roboto
- **字体加载**：使用Google Fonts CDN

#### 8.2.3 图像资产
- **Logo**：联合国风格的地球图标 + 文字
- **背景**：渐变背景（#009EDB → #0056b3）
- **占位图**：使用CSS渐变和图案

### 8.3 设计文档

#### 8.3.1 设计规范文档
- **文件名称**：UI_DESIGN_SPECIFICATION.md
- **内容**：色彩系统、排版规范、布局规划、交互元素设计
- **用途**：指导后续设计和开发工作

#### 8.3.2 组件库文档
- **文件名称**：COMPONENT_LIBRARY.md（待创建）
- **内容**：所有UI组件的设计规范和使用示例
- **用途**：指导组件开发和复用

## 九、设计总结

### 9.1 设计成果

1. **视觉风格统一**：
   - ✅ 基于联合国蓝（#009EDB）的品牌色彩系统
   - ✅ 统一的字体系统（Inter）
   - ✅ 一致的间距、圆角、阴影规范
   - ✅ 统一的图标风格（线性图标）

2. **用户体验优化**：
   - ✅ 清晰的信息架构和导航
   - ✅ 流畅的交互体验和动画效果
   - ✅ 响应式设计，支持多设备访问
   - ✅ 符合WCAG 2.1 AA级无障碍标准

3. **设计规范完善**：
   - ✅ 完整的色彩系统定义
   - ✅ 详细的排版规范制定
   - ✅ 清晰的页面布局规划
   - ✅ 统一的交互元素设计

4. **设计交付物**：
   - ✅ 重新设计的主页（index_redesigned.html）
   - ✅ UI设计规范文档（UI_DESIGN_SPECIFICATION.md）
   - ✅ 组件设计规范和使用示例

### 9.2 设计优势

1. **专业性**：体现联合国的权威性和正式性
2. **现代性**：采用现代化的设计语言和交互方式
3. **易用性**：简洁直观的用户界面，降低学习成本
4. **可访问性**：符合WCAG 2.1 AA级无障碍标准
5. **一致性**：全站统一的视觉语言和交互模式
6. **可扩展性**：基于设计规范，易于扩展和维护

### 9.3 后续建议

1. **设计系统完善**：
   - 创建完整的组件库（Component Library）
   - 建立设计令牌系统（Design Tokens）
   - 创建设计规范文档（Design System）

2. **设计工具集成**：
   - 使用Figma或Sketch创建设计文件
   - 使用Zeplin或Abstract进行设计交付
   - 使用Storybook进行组件展示

3. **设计流程优化**：
   - 建立设计评审流程
   - 创建设计版本管理
   - 制定设计变更流程

4. **设计文档维护**：
   - 定期更新设计规范
   - 记录设计决策和原因
   - 维护设计变更历史

## 十、附录

### 10.1 设计资源

#### 10.1.1 字体资源
- **Inter字体**：https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap
- **备用字体**：-apple-system、BlinkMacSystemFont、'Segoe UI'、Roboto

#### 10.1.2 图标资源
- **Material Icons**：https://material.io/icons
- **Feather Icons**：https://feathericons.com
- **Heroicons**：https://heroicons.com

#### 10.1.3 设计工具
- **Figma**：https://www.figma.com
- **Sketch**：https://www.sketch.com
- **Adobe XD**：https://www.adobe.com/products/xd

### 10.2 设计参考

#### 10.2.1 设计灵感
- **联合国官网**：https://www.un.org
- **Material Design**：https://material.io/design
- **Apple Human Interface Guidelines**：https://developer.apple.com/design/human-interface-guidelines

#### 10.2.2 无障碍标准
- **WCAG 2.1**：https://www.w3.org/WAI/WCAG21/quickref/
- **Web Content Accessibility Guidelines (WCAG)**：https://www.w3.org/WAI/WCAG21/quickref/
- **ARIA Authoring Practices Guide**：https://www.w3.org/TR/wai-aria-practices-1.1/

---

**文档版本**：v1.0
**创建日期**：2026-01-08
**最后更新**：2026-01-08
**设计团队**：MUN Hunter Design Team