# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AlertRuleTemplateBody(DaraModel):
    def __init__(
        self,
        description: str = None,
        labels: str = None,
        rule_configs: str = None,
        scenes: str = None,
        schema_version: str = None,
        status: int = None,
        template_name: str = None,
    ):
        # 模板描述
        self.description = description
        # 业务级 key-value 标签，JSON 对象字符串，如 {"env":"prod"}，缺省为空对象；空串等价于不传
        self.labels = labels
        # 规则配置，v2 wire JSON 对象字符串，顶层必须包含 datasourceConfig
        self.rule_configs = rule_configs
        # 场景标签，JSON 数组字符串，如 ["Runbook"]，缺省为空数组；空串等价于不传
        self.scenes = scenes
        # 模板 schema 版本，缺省为 v2；v1 已被后端拒绝
        self.schema_version = schema_version
        # 模板启用状态：1 启用，0 禁用；缺省为 1
        self.status = status
        # 模板名称
        self.template_name = template_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['description'] = self.description

        if self.labels is not None:
            result['labels'] = self.labels

        if self.rule_configs is not None:
            result['ruleConfigs'] = self.rule_configs

        if self.scenes is not None:
            result['scenes'] = self.scenes

        if self.schema_version is not None:
            result['schemaVersion'] = self.schema_version

        if self.status is not None:
            result['status'] = self.status

        if self.template_name is not None:
            result['templateName'] = self.template_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('labels') is not None:
            self.labels = m.get('labels')

        if m.get('ruleConfigs') is not None:
            self.rule_configs = m.get('ruleConfigs')

        if m.get('scenes') is not None:
            self.scenes = m.get('scenes')

        if m.get('schemaVersion') is not None:
            self.schema_version = m.get('schemaVersion')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('templateName') is not None:
            self.template_name = m.get('templateName')

        return self

