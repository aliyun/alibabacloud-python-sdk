# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class UpdateDataAgentResponseBody(DaraModel):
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
        user_id: str = None,
    ):
        # The list of names of context models associated with the DataAgent after the update.
        self.context_models = context_models
        # The creation time in ISO 8601 format in the UTC time zone, accurate to seconds.
        self.created_at = created_at
        # The updated description of the DataAgent. An empty string is returned if it is not set.
        self.description = description
        # The updated display name. An empty string `""` is returned if it is not set (it is not backfilled with `name`). When displaying, fall back to `displayName || name`.
        self.display_name = display_name
        # The name of the DataAgent, which is the same as the name passed in the request path.
        self.name = name
        # The ARN of the RAM role assumed by the DataAgent after the update. The format is acs:ram::123456789012****:role/<role name>.
        self.role_arn = role_arn
        # The updated system prompt. An empty string is returned if it is not set.
        self.system_prompt = system_prompt
        # The time when this update takes effect. The format is the same as createdAt.
        self.updated_at = updated_at
        # The ID of the Alibaba Cloud account to which the DataAgent belongs.
        self.user_id = user_id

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

        if self.user_id is not None:
            result['userId'] = self.user_id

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

        if m.get('userId') is not None:
            self.user_id = m.get('userId')

        return self

