"""统一的日志入口（上架合规版）。

规则要求日志只能来自 ``from astrbot.api import logger``，所以各模块不再使用
Python 内置 ``logging``；这里再补一层"未初始化时的静默兜底"，
让模块在非 AstrBot 环境（例如单元测试）下也不会因为 logger 为 None 而崩。
"""

from __future__ import annotations

from typing import Any

import astrbot.api as api


class _SilentLogger:
    """astrbot 尚未注入 logger 时的静默占位（不写任何输出）。"""

    def __getattr__(self, _name: str):
        def _noop(*_args: Any, **_kwargs: Any) -> None:
            return None

        return _noop


_SILENT = _SilentLogger()


def get_logger() -> Any:
    """返回 astrbot 的 logger；未初始化时返回静默 logger。"""
    return getattr(api, "logger", None) or _SILENT


def fallback_logger(log: Any = None) -> Any:
    """调用方没传 log 时用它：优先 astrbot logger，其次静默。"""
    return log if log is not None else get_logger()
