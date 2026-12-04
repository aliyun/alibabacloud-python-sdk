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
        # The template description.
        self.description = description
        # The business-level key-value labels. This is a JSON object string, such as {"env":"prod"}. The default value is an empty object. An empty string is equivalent to not passing this parameter.
        self.labels = labels
        # The rule configurations. This is a v2 wire JSON object string, and the top level must include datasourceConfig.
        self.rule_configs = rule_configs
        # The scenario labels. This is a JSON array string, such as ["Runbook"]. The default value is an empty array. An empty string is equivalent to not passing this parameter.
        self.scenes = scenes
        # The schema version of the template. The default value is v2. v1 is rejected by the backend.
        self.schema_version = schema_version
        # The enabling status of the template. Valid values: 1: Enabled. 0: Disabled. Default value: 1.
        self.status = status
        # The template name.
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

