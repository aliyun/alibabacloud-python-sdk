# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sls20201230 import models as main_models
from darabonba.model import DaraModel

class ListDataAgentsResponseBody(DaraModel):
    def __init__(
        self,
        items: List[main_models.ListDataAgentsResponseBodyItems] = None,
        next_token: str = None,
    ):
        # The list of DataAgents, sorted by creation time in descending order. An empty array is returned if no matching results are found.
        self.items = items
        # The pagination cursor for the next page. This field is not returned when the last page is reached, and no further requests are needed.
        self.next_token = next_token

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['items'].append(k1.to_map() if k1 else None)

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.items = []
        if m.get('items') is not None:
            for k1 in m.get('items'):
                temp_model = main_models.ListDataAgentsResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        return self

class ListDataAgentsResponseBodyItems(DaraModel):
    def __init__(
        self,
        context_models: List[str] = None,
        created_at: str = None,
        description: str = None,
        display_name: str = None,
        name: str = None,
        role_arn: str = None,
        system_prompt: str = None,
        updated_at: str = None,
    ):
        # The list of context model names associated with the DataAgent.
        self.context_models = context_models
        # The creation time in ISO 8601 format in the UTC time zone, accurate to seconds.
        self.created_at = created_at
        # The description of the DataAgent. An empty string is returned if not set.
        self.description = description
        # The display name. An empty string is returned if not set, and it is not backfilled with the name value. When displaying, fall back to displayName || name.
        self.display_name = display_name
        # The name of the DataAgent.
        self.name = name
        # The ARN of the RAM role assumed by the DataAgent.
        self.role_arn = role_arn
        # The system prompt of the DataAgent. An empty string is returned if not set.
        self.system_prompt = system_prompt
        # The time of the last update. The format is the same as createdAt.
        self.updated_at = updated_at

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.context_models is not None:
            result['contextModels'] = self.context_models

        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.description is not None:
            result['description'] = self.description

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.name is not None:
            result['name'] = self.name

        if self.role_arn is not None:
            result['roleArn'] = self.role_arn

        if self.system_prompt is not None:
            result['systemPrompt'] = self.system_prompt

        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('contextModels') is not None:
            self.context_models = m.get('contextModels')

        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('roleArn') is not None:
            self.role_arn = m.get('roleArn')

        if m.get('systemPrompt') is not None:
            self.system_prompt = m.get('systemPrompt')

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        return self

