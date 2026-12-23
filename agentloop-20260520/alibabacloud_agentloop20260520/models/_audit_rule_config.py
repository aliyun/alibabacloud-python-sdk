# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from darabonba.model import DaraModel

class AuditRuleConfig(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
        id: str = None,
        name: str = None,
        revision: int = None,
        rule_group: str = None,
        rule_json: Dict[str, Any] = None,
        rule_kind: str = None,
    ):
        # 整条规则的总开关。关闭时保留专属配置。
        # 
        # This parameter is required.
        self.enabled = enabled
        # 空间内唯一且稳定的业务标识。
        # 
        # This parameter is required.
        self.id = id
        # 展示名称，长度为 1～80 个字符。内置规则名称由目录提供。
        # 
        # This parameter is required.
        self.name = name
        # 服务端维护的版本号，尚未保存的内置规则为 0。
        # 
        # This parameter is required.
        self.revision = revision
        # 规则的展示分组。
        # 
        # This parameter is required.
        self.rule_group = rule_group
        # 开放的 JSON 对象。成员名、嵌套结构和业务校验由对应规则模块定义，接口按原有层级传递。
        # 
        # This parameter is required.
        self.rule_json = rule_json
        # 由服务端返回。builtIn 为内置规则，custom 为自定义规则。
        # 
        # This parameter is required.
        self.rule_kind = rule_kind

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enabled is not None:
            result['enabled'] = self.enabled

        if self.id is not None:
            result['id'] = self.id

        if self.name is not None:
            result['name'] = self.name

        if self.revision is not None:
            result['revision'] = self.revision

        if self.rule_group is not None:
            result['ruleGroup'] = self.rule_group

        if self.rule_json is not None:
            result['ruleJson'] = self.rule_json

        if self.rule_kind is not None:
            result['ruleKind'] = self.rule_kind

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('revision') is not None:
            self.revision = m.get('revision')

        if m.get('ruleGroup') is not None:
            self.rule_group = m.get('ruleGroup')

        if m.get('ruleJson') is not None:
            self.rule_json = m.get('ruleJson')

        if m.get('ruleKind') is not None:
            self.rule_kind = m.get('ruleKind')

        return self

