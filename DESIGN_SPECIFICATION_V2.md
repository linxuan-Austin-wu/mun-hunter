# MUN Hunter 设计规范文档
## 橙/白、橙/黑蜡笔线条风格设计系统

---

## 1. 设计理念

### 1.1 核心概念
- **蜡笔线条风格**：采用手绘风格的粗线条和有机形状
- **现代创新**：突破传统"old school"风格，融入现代设计元素
- **视觉统一**：橙/白、橙/黑的配色方案贯穿整个网站
- **用户体验**：流畅的交互和直观的反馈

### 1.2 设计原则
- **简洁性**：去除不必要的装饰，突出核心功能
- **一致性**：统一的视觉语言和交互模式
- **可访问性**：确保所有用户都能轻松使用
- **性能优先**：优化动画和交互，确保流畅体验

---

## 2. 色彩系统

### 2.1 主色调
```css
--color-primary: #FF6B35;          /* 活力橙 */
--color-primary-light: #FF8C61;     /* 浅橙色 */
--color-primary-dark: #E55A2B;      /* 深橙色 */
--color-secondary: #FF9F1C;         /* 辅助橙 */
```

### 2.2 中性色
```css
--color-white: #FFFFFF;              /* 纯白 */
--color-off-white: #FDF6F0;         /* 米白 */
--color-light-gray: #E8E8E8;        /* 浅灰 */
--color-gray: #A0A0A0;             /* 中灰 */
--color-dark-gray: #4A4A4A;         /* 深灰 */
--color-black: #1A1A1A;             /* 纯黑 */
```

### 2.3 功能色
```css
--color-success: #4CAF50;           /* 成功绿 */
--color-warning: #FFC107;           /* 警告黄 */
--color-error: #F44336;            /* 错误红 */
--color-info: #2196F3;             /* 信息蓝 */
```

### 2.4 蜡笔线条色
```css
--color-crayon-orange: #FF6B35;     /* 蜡笔橙 */
--color-crayon-black: #1A1A1A;      /* 蜡笔黑 */
--color-crayon-white: #FFFFFF;       /* 蜡笔白 */
--color-crayon-accent: #FFB347;     /* 蜡笔强调色 */
```

---

## 3. 排版系统

### 3.1 字体族
```css
--font-family-primary: 'Comic Neue', 'Chalkboard SE', 'Marker Felt', sans-serif;
--font-family-secondary: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
```

### 3.2 字体大小
```css
--font-size-xs: 12px;              /* 极小文字 */
--font-size-sm: 14px;              /* 小文字 */
--font-size-base: 16px;            /* 基础文字 */
--font-size-lg: 18px;              /* 大文字 */
--font-size-xl: 24px;              /* 特大文字 */
--font-size-2xl: 32px;            /* 超大文字 */
--font-size-3xl: 48px;            /* 巨大文字 */
```

### 3.3 字重
```css
--font-weight-light: 300;
--font-weight-normal: 400;
--font-weight-medium: 500;
--font-weight-bold: 700;
--font-weight-black: 900;
```

### 3.4 行高
```css
--line-height-tight: 1.2;
--line-height-normal: 1.5;
--line-height-relaxed: 1.8;
```

---

## 4. 间距系统

### 4.1 间距单位
```css
--spacing-xs: 4px;
--spacing-sm: 8px;
--spacing-md: 16px;
--spacing-lg: 24px;
--spacing-xl: 32px;
--spacing-2xl: 48px;
--spacing-3xl: 64px;
```

### 4.2 布局间距
```css
--container-padding: 24px;
--section-spacing: 48px;
--element-spacing: 16px;
```

---

## 5. 圆角系统

```css
--radius-none: 0;
--radius-sm: 4px;
--radius-md: 8px;
--radius-lg: 12px;
--radius-xl: 16px;
--radius-2xl: 24px;
--radius-full: 9999px;
```

### 蜡笔风格圆角
```css
--radius-crayon-sm: 6px;
--radius-crayon-md: 10px;
--radius-crayon-lg: 16px;
--radius-crayon-xl: 24px;
```

---

## 6. 阴影系统

### 6.1 基础阴影
```css
--shadow-xs: 0 1px 2px rgba(0, 0, 0, 0.05);
--shadow-sm: 0 2px 4px rgba(0, 0, 0, 0.1);
--shadow-md: 0 4px 8px rgba(0, 0, 0, 0.12);
--shadow-lg: 0 8px 16px rgba(0, 0, 0, 0.15);
--shadow-xl: 0 16px 32px rgba(0, 0, 0, 0.2);
```

### 6.2 蜡笔风格阴影
```css
--shadow-crayon-sm: 3px 3px 0px rgba(26, 26, 26, 0.8);
--shadow-crayon-md: 5px 5px 0px rgba(26, 26, 26, 0.8);
--shadow-crayon-lg: 8px 8px 0px rgba(26, 26, 26, 0.8);
```

---

## 7. 边框系统

### 7.1 基础边框
```css
--border-width-thin: 1px;
--border-width-medium: 2px;
--border-width-thick: 3px;
--border-width-crayon: 3px;
```

### 7.2 边框样式
```css
--border-style-solid: solid;
--border-style-dashed: dashed;
--border-style-dotted: dotted;
--border-style-crayon: solid; /* 蜡笔风格使用粗实线 */
```

### 7.3 边框颜色
```css
--border-color-light: #E8E8E8;
--border-color-medium: #A0A0A0;
--border-color-dark: #4A4A4A;
--border-color-crayon: #1A1A1A;
```

---

## 8. 动画系统（性能优化版）

### 8.1 过渡时间
```css
--transition-duration-fast: 150ms;
--transition-duration-base: 200ms;
--transition-duration-slow: 300ms;
```

### 8.2 缓动函数
```css
--ease-out: cubic-bezier(0.215, 0.61, 0.355, 1);
--ease-in-out: cubic-bezier(0.645, 0.045, 0.355, 1);
--ease-bounce: cubic-bezier(0.68, -0.55, 0.265, 1.55);
```

### 8.3 性能优化动画
```css
/* 使用transform和opacity，避免触发重排 */
.animate-fade-in {
    animation: fadeIn 0.2s var(--ease-out);
    will-change: opacity;
}

.animate-slide-up {
    animation: slideUp 0.2s var(--ease-out);
    will-change: transform, opacity;
}

.animate-scale {
    animation: scale 0.2s var(--ease-out);
    will-change: transform;
}

@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}

@keyframes slideUp {
    from {
        opacity: 0;
        transform: translateY(10px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes scale {
    from {
        transform: scale(0.95);
    }
    to {
        transform: scale(1);
    }
}
```

### 8.4 硬件加速
```css
.gpu-accelerated {
    transform: translateZ(0);
    backface-visibility: hidden;
    perspective: 1000px;
}
```

---

## 9. 组件库

### 9.1 按钮组件

#### 主按钮
```css
.btn-primary {
    background: var(--color-primary);
    color: var(--color-white);
    border: 3px solid var(--color-crayon-black);
    border-radius: var(--radius-crayon-md);
    padding: 12px 24px;
    font-size: var(--font-size-base);
    font-weight: var(--font-weight-bold);
    box-shadow: var(--shadow-crayon-md);
    transition: all var(--transition-duration-base) var(--ease-out);
    will-change: transform, box-shadow;
}

.btn-primary:hover {
    background: var(--color-primary-light);
    transform: translate(-2px, -2px);
    box-shadow: var(--shadow-crayon-lg);
}

.btn-primary:active {
    transform: translate(0, 0);
    box-shadow: var(--shadow-crayon-sm);
}
```

#### 次按钮
```css
.btn-secondary {
    background: var(--color-white);
    color: var(--color-crayon-black);
    border: 3px solid var(--color-crayon-black);
    border-radius: var(--radius-crayon-md);
    padding: 12px 24px;
    font-size: var(--font-size-base);
    font-weight: var(--font-weight-bold);
    box-shadow: var(--shadow-crayon-md);
    transition: all var(--transition-duration-base) var(--ease-out);
}

.btn-secondary:hover {
    background: var(--color-off-white);
    transform: translate(-2px, -2px);
}
```

### 9.2 输入框组件

```css
.input-field {
    width: 100%;
    padding: 12px 16px;
    border: 3px solid var(--color-crayon-black);
    border-radius: var(--radius-crayon-md);
    font-size: var(--font-size-base);
    font-family: var(--font-family-secondary);
    background: var(--color-white);
    box-shadow: var(--shadow-crayon-sm);
    transition: all var(--transition-duration-base) var(--ease-out);
    will-change: border-color, box-shadow;
}

.input-field:focus {
    outline: none;
    border-color: var(--color-primary);
    box-shadow: 0 0 0 4px rgba(255, 107, 53, 0.2);
}

.input-field::placeholder {
    color: var(--color-gray);
}
```

### 9.3 卡片组件

```css
.card {
    background: var(--color-white);
    border: 3px solid var(--color-crayon-black);
    border-radius: var(--radius-crayon-lg);
    padding: var(--spacing-lg);
    box-shadow: var(--shadow-crayon-md);
    transition: all var(--transition-duration-base) var(--ease-out);
    will-change: transform, box-shadow;
}

.card:hover {
    transform: translate(-4px, -4px);
    box-shadow: var(--shadow-crayon-lg);
}
```

### 9.4 标签组件

```css
.tag {
    display: inline-block;
    padding: 6px 12px;
    background: var(--color-primary);
    color: var(--color-white);
    border: 2px solid var(--color-crayon-black);
    border-radius: var(--radius-crayon-sm);
    font-size: var(--font-size-sm);
    font-weight: var(--font-weight-bold);
    box-shadow: var(--shadow-crayon-sm);
}

.tag-secondary {
    background: var(--color-white);
    color: var(--color-crayon-black);
}
```

---

## 10. 布局系统

### 10.1 容器
```css
.container {
    width: 100%;
    max-width: 1200px;
    margin: 0 auto;
    padding: 0 var(--container-padding);
}

.container-sm {
    max-width: 800px;
}

.container-lg {
    max-width: 1400px;
}
```

### 10.2 网格系统
```css
.grid {
    display: grid;
    gap: var(--spacing-md);
}

.grid-2 {
    grid-template-columns: repeat(2, 1fr);
}

.grid-3 {
    grid-template-columns: repeat(3, 1fr);
}

.grid-4 {
    grid-template-columns: repeat(4, 1fr);
}

@media (max-width: 768px) {
    .grid-2,
    .grid-3,
    .grid-4 {
        grid-template-columns: 1fr;
    }
}
```

### 10.3 Flex布局
```css
.flex {
    display: flex;
}

.flex-center {
    display: flex;
    align-items: center;
    justify-content: center;
}

.flex-between {
    display: flex;
    align-items: center;
    justify-content: space-between;
}

.flex-column {
    display: flex;
    flex-direction: column;
}
```

---

## 11. 响应式断点

```css
--breakpoint-xs: 480px;
--breakpoint-sm: 640px;
--breakpoint-md: 768px;
--breakpoint-lg: 1024px;
--breakpoint-xl: 1280px;
--breakpoint-2xl: 1536px;
```

---

## 12. 性能优化指南

### 12.1 动画优化
- ✅ 使用`transform`和`opacity`进行动画
- ✅ 使用`will-change`提示浏览器优化
- ✅ 使用`translateZ(0)`启用硬件加速
- ✅ 避免在动画中使用`top`、`left`、`width`、`height`
- ✅ 减少动画持续时间（≤300ms）
- ✅ 使用`requestAnimationFrame`进行复杂动画

### 12.2 渲染优化
- ✅ 避免强制同步布局（FSL）
- ✅ 使用`content-visibility: auto`优化长列表
- ✅ 使用`contain`属性限制渲染范围
- ✅ 懒加载图片和组件
- ✅ 使用虚拟滚动处理大量数据

### 12.3 网络优化
- ✅ 压缩和合并CSS/JS文件
- ✅ 使用CDN加载静态资源
- ✅ 实现资源预加载
- ✅ 使用HTTP/2或HTTP/3
- ✅ 启用Gzip压缩

---

## 13. 可访问性标准

### 13.1 色彩对比度
- ✅ 正常文字：至少4.5:1
- ✅ 大文字（18pt+）：至少3:1
- ✅ 图形元素：至少3:1

### 13.2 键盘导航
- ✅ 所有交互元素可通过键盘访问
- ✅ 清晰的焦点指示器
- ✅ 逻辑的Tab顺序

### 13.3 屏幕阅读器
- ✅ 适当的ARIA标签
- ✅ 语义化HTML
- ✅ 替代文本（alt text）

---

## 14. 浏览器兼容性

### 14.1 支持的浏览器
- ✅ Chrome 90+
- ✅ Firefox 88+
- ✅ Safari 14+
- ✅ Edge 90+

### 14.2 降级策略
- ✅ CSS变量不支持时使用回退值
- ✅ 动画不支持时提供静态替代
- ✅ JavaScript不支持时提供基本功能

---

## 15. 设计交付物

### 15.1 设计文件
- [index_advanced.html](index_advanced.html) - 主页（蜡笔线条风格）
- [results_refactored.html](results_refactored.html) - 搜索结果页（保持现有设计）

### 15.2 设计资产
- Logo图片（用户提供）
- 字体文件（Comic Neue、Inter）
- 图标库（蜡笔风格图标）

### 15.3 文档
- 设计规范文档（本文档）
- 组件使用指南
- 性能优化指南

---

## 16. 版本历史

### v2.0.0 (2026-01-09)
- ✅ 全新橙/白、橙/黑蜡笔线条风格设计系统
- ✅ 性能优化的动画系统
- ✅ 现代化组件库
- ✅ 完整的响应式设计
- ✅ 可访问性标准

### v1.0.0 (2026-01-08)
- 初始设计系统
- 联合国蓝配色方案

---

**文档版本**: 2.0.0  
**最后更新**: 2026-01-09  
**维护者**: MUN Hunter Design Team