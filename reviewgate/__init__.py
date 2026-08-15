# -*- coding: utf-8 -*-
"""reviewgate — AI 代码审查与 PR 治理平台。

针对「AI 高采用度下代码审查成为新瓶颈」的行业痛点（Faros AI 报告：
人均 epic 完成量 +66.2%，但每周部署 -11.7%），提供：
  * AI 多维代码审查（安全/质量/风格/测试/依赖）
  * PR 审阅瓶颈治理（review 延迟 / merge 延迟 / 负载分布 / 自动巡检）
  * 可插拔 LLM Provider 与 Git 平台集成
  * 报告生成（JSON / Markdown / HTML / SARIF）
"""

from .version import __version__, __prog__

__all__ = ["__version__", "__prog__"]
