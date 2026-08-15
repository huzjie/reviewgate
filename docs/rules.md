# 静态规则

reviewgate 内置 19 条静态规则，分六类。所有规则都是**确定性**、**零成本**、**离线可跑**的。

## security（安全）

| 规则 id | 说明 | 严重度 |
|---|---|---|
| security.secrets | 硬编码密钥（AWS/GitHub/OpenAI/Slack/JWT/私钥等 13 种模式） | critical |
| security.sql_injection | 字符串拼接 SQL | high |
| security.xss | innerHTML / v-html / document.write 等 XSS sink | high |
| security.path_traversal | `../` 或输入拼接路径 | high |
| security.command_injection | os.system / shell=True / eval / exec | critical |
| security.hardcoded_creds | password/token= 字面量 | critical |

## quality（质量）

| 规则 id | 说明 | 严重度 |
|---|---|---|
| quality.complexity | 超长行、复合布尔条件 | low |
| quality.duplication | 同一行重复 ≥3 次 | low |
| quality.error_handling | 裸 `except:` | medium |
| quality.magic_number | 魔法数字 | info |
| quality.todo | TODO/FIXME 标记 | info |

## style（风格）

| 规则 id | 说明 | 严重度 |
|---|---|---|
| style.naming | Python 驼峰命名 | info |
| style.formatting | 尾随空白 / Tab 缩进 | info |
| style.line_length | 行超长（>120） | info |

## testing（测试）

| 规则 id | 说明 | 严重度 |
|---|---|---|
| testing.ci_gaming | **CI 作弊**：跳过测试、noqa、放松阈值、关掉 CI | high |
| testing.test_coverage | 新增/改动源码缺测试 | info |

## deps（依赖）

| 规则 id | 说明 | 严重度 |
|---|---|---|
| deps.pinning | 依赖未锁定精确版本 | medium |
| deps.vulnerability | 已知漏洞依赖 | high |

## performance（性能）

| 规则 id | 说明 | 严重度 |
|---|---|---|
| performance.hot_path | 循环内查询（N+1） | medium |

## 过滤规则

```yaml
rules:
  categories: [security, testing]   # 只跑这两类
  enabled: [security.secrets]        # 只跑这一条
  severity_min: high                 # 只报告 high 及以上
```

## 新增规则

见 [贡献指南](contributing.md#adding-a-static-rule)。
