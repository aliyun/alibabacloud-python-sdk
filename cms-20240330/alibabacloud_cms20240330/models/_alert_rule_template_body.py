# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class AlertRuleTemplateBody(DaraModel):
    def __init__(
        self,
        description: str = None,
        labels: str = None,
        resource_group_id: str = None,
        rule_configs: str = None,
        scenes: str = None,
        schema_version: str = None,
        status: int = None,
        tags: List[main_models.Tag] = None,
        template_name: str = None,
    ):
        # 模板描述
        self.description = description
        # 业务级 key-value 标签，JSON 对象字符串，如 {"env":"prod"}，缺省为空对象；空串等价于不传
        self.labels = labels
        # 仅自定义 v2 模板支持。创建时可指定资源组，须通过前置鉴权确认；省略时由前置检查确定。更新已有模板时仅允许省略或传入原资源组，迁移资源组请使用 ChangeResourceGroup。不能通过 labels 设置或修改资源组。
        self.resource_group_id = resource_group_id
        # 规则配置，v2 wire JSON 对象字符串，顶层必须包含 datasourceConfig
        self.rule_configs = rule_configs
        # 场景标签，JSON 数组字符串，如 ["Runbook"]，缺省为空数组；空串等价于不传
        self.scenes = scenes
        # 模板 schema 版本，缺省为 v2；v1 已被后端拒绝
        self.schema_version = schema_version
        # 模板启用状态：1 启用，0 禁用；缺省为 1
        self.status = status
        # 仅自定义 v2 模板支持。省略时不额外替换用户标签；空数组清空用户标签；非空数组替换整个用户标签集合。与 labels 同键不同值时返回参数错误。最多 20 个标签，key/value 最长 64 个字符；key 不得为空、重复、以 _ 开头或为 acs:rm:rgId。内部标签与资源组字段不作为用户标签返回。
        self.tags = tags
        # 模板名称
        self.template_name = template_name

    def validate(self):
        if self.tags:
            for v1 in self.tags:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['description'] = self.description

        if self.labels is not None:
            result['labels'] = self.labels

        if self.resource_group_id is not None:
            result['resourceGroupId'] = self.resource_group_id

        if self.rule_configs is not None:
            result['ruleConfigs'] = self.rule_configs

        if self.scenes is not None:
            result['scenes'] = self.scenes

        if self.schema_version is not None:
            result['schemaVersion'] = self.schema_version

        if self.status is not None:
            result['status'] = self.status

        result['tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['tags'].append(k1.to_map() if k1 else None)

        if self.template_name is not None:
            result['templateName'] = self.template_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('labels') is not None:
            self.labels = m.get('labels')

        if m.get('resourceGroupId') is not None:
            self.resource_group_id = m.get('resourceGroupId')

        if m.get('ruleConfigs') is not None:
            self.rule_configs = m.get('ruleConfigs')

        if m.get('scenes') is not None:
            self.scenes = m.get('scenes')

        if m.get('schemaVersion') is not None:
            self.schema_version = m.get('schemaVersion')

        if m.get('status') is not None:
            self.status = m.get('status')

        self.tags = []
        if m.get('tags') is not None:
            for k1 in m.get('tags'):
                temp_model = main_models.Tag()
                self.tags.append(temp_model.from_map(k1))

        if m.get('templateName') is not None:
            self.template_name = m.get('templateName')

        return self

