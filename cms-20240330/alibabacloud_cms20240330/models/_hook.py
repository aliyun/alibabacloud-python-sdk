# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class Hook(DaraModel):
    def __init__(
        self,
        debug: bool = None,
        description: str = None,
        enable: bool = None,
        event: str = None,
        execution: main_models.HookExecution = None,
        invisible: bool = None,
        match: List[str] = None,
        name: str = None,
        schema_version: str = None,
        scope: str = None,
    ):
        self.debug = debug
        self.description = description
        # 仅为 true 时执行；未配置时不启用。
        self.enable = enable
        # 每个 Hook 仅处理一个事件。
        self.event = event
        # 配置该 Hook 的同步执行、总超时、重试次数和非法返回值处理策略。
        self.execution = execution
        # 为 true 时，Hook 调用事件不发送给前端，无论是否开启 debug。
        self.invisible = invisible
        # 仅 ToolStart、ToolEnd 按实际工具名称精确匹配，支持 Read、Write、Bash、Edit 等工具名称，不支持通配符；空数组不限制工具，其他事件忽略此字段。
        self.match = match
        # 仅允许数字、英文字母、下划线和连字符，不能为空；同名 Hook 仍按列表顺序独立执行。
        self.name = name
        self.schema_version = schema_version
        # all 表示 Chat 和 Mission；chat 或 mission 表示仅对应场景生效。
        self.scope = scope

    def validate(self):
        if self.execution:
            self.execution.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.debug is not None:
            result['debug'] = self.debug

        if self.description is not None:
            result['description'] = self.description

        if self.enable is not None:
            result['enable'] = self.enable

        if self.event is not None:
            result['event'] = self.event

        if self.execution is not None:
            result['execution'] = self.execution.to_map()

        if self.invisible is not None:
            result['invisible'] = self.invisible

        if self.match is not None:
            result['match'] = self.match

        if self.name is not None:
            result['name'] = self.name

        if self.schema_version is not None:
            result['schemaVersion'] = self.schema_version

        if self.scope is not None:
            result['scope'] = self.scope

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('debug') is not None:
            self.debug = m.get('debug')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('enable') is not None:
            self.enable = m.get('enable')

        if m.get('event') is not None:
            self.event = m.get('event')

        if m.get('execution') is not None:
            temp_model = main_models.HookExecution()
            self.execution = temp_model.from_map(m.get('execution'))

        if m.get('invisible') is not None:
            self.invisible = m.get('invisible')

        if m.get('match') is not None:
            self.match = m.get('match')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('schemaVersion') is not None:
            self.schema_version = m.get('schemaVersion')

        if m.get('scope') is not None:
            self.scope = m.get('scope')

        return self

class HookExecution(DaraModel):
    def __init__(
        self,
        fail_result: str = None,
        instruction: str = None,
        max_retry: int = None,
        timeout_seconds: int = None,
        type: str = None,
    ):
        # 重试后 Handler 返回值仍不合法时，按 allow 或 reject 处理。
        self.fail_result = fail_result
        # prompt 类型为提示词，bash 类型为 Bash 脚本，python3 类型为 Python 3 脚本，hint 类型为直接追加到上下文的文本；这四种类型必须提供非空 UTF-8 文本。
        self.instruction = instruction
        # 失败后的额外尝试次数，取值范围为 0–3 次。
        self.max_retry = max_retry
        # 超时范围为 1–30 秒，该 Hook 的全部尝试与等待共用此超时。
        self.timeout_seconds = timeout_seconds
        # 仅支持 prompt、bash、python3 和 hint。
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.fail_result is not None:
            result['failResult'] = self.fail_result

        if self.instruction is not None:
            result['instruction'] = self.instruction

        if self.max_retry is not None:
            result['maxRetry'] = self.max_retry

        if self.timeout_seconds is not None:
            result['timeoutSeconds'] = self.timeout_seconds

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('failResult') is not None:
            self.fail_result = m.get('failResult')

        if m.get('instruction') is not None:
            self.instruction = m.get('instruction')

        if m.get('maxRetry') is not None:
            self.max_retry = m.get('maxRetry')

        if m.get('timeoutSeconds') is not None:
            self.timeout_seconds = m.get('timeoutSeconds')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

