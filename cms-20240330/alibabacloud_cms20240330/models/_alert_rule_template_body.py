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
        # The template description.
        self.description = description
        # Business-level key-value labels, represented as a JSON object string, such as {"env":"prod"}. The default value is an empty object. An empty string is equivalent to not passing this parameter.
        self.labels = labels
        # Supported only for custom v2 templates. You can specify a resource group when creating a template, which must be confirmed through pre-authentication. If omitted, it is determined by pre-checks. When updating an existing template, you can only omit this parameter or pass the original resource group. To migrate a resource group, use ChangeResourceGroup. You cannot set or modify the resource group through labels.
        self.resource_group_id = resource_group_id
        # The rule configuration, represented as a v2 wire JSON object string. The top level must contain datasourceConfig.
        self.rule_configs = rule_configs
        # Scenario tags, represented as a JSON array string, such as ["Runbook"]. The default value is an empty array. An empty string is equivalent to not passing this parameter.
        self.scenes = scenes
        # The schema version of the template. The default value is v2. v1 is rejected by the backend.
        self.schema_version = schema_version
        # The enabling status of the template. Valid values:
        # - 1: Enabled.
        # - 0: Disabled.
        # Default value: 1.
        self.status = status
        # Supported only for custom v2 templates. If omitted, user tags are not additionally replaced. An empty array clears user tags. A non-empty array replaces the entire set of user tags. If a key has different values in tags and labels, a parameter error is returned. A maximum of 20 tags are allowed. The key and value can be up to 64 characters in length. The key cannot be empty, duplicate, start with an underscore (_), or be acs:rm:rgId. Internal tags and resource group fields are not returned as user tags.
        self.tags = tags
        # The template name.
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

