# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class CreateDataAgentRequest(DaraModel):
    def __init__(
        self,
        context_models: List[str] = None,
        description: str = None,
        display_name: str = None,
        name: str = None,
        role_arn: str = None,
        system_prompt: str = None,
    ):
        # The list of context model names associated with the DataAgent. Context models provide business semantics (data sources, metrics, dimensions, and terms) for the DataAgent. After association, the DataAgent can locate your log data when answering questions.
        # 
        # This parameter is required.
        self.context_models = context_models
        # The description of the DataAgent. It is used to describe its scope of responsibilities and applicable scenarios. It is only for display and search purposes and does not affect runtime behavior. The keyword parameter in the list operation performs fuzzy matching with this description.
        self.description = description
        # The display name. A short title for UI display. It can contain Chinese characters, spaces, and punctuation marks, with a maximum length of 256 characters (calculated by character count, not byte count). If this parameter is not passed or an empty string is passed, it indicates that it is not set. In this case, the operation returns an empty string `""` (it is not backfilled with `name`). For display, you can fall back to `displayName || name`.
        self.display_name = display_name
        # The name of the DataAgent. It must be unique within the same account. It can contain only uppercase and lowercase letters, digits, underscores (_), and hyphens (-), and must be 4 to 128 characters in length. It cannot be modified after creation. Subsequent queries, updates, and deletions of the DataAgent and its sessions use this name to locate the resource.
        # 
        # This parameter is required.
        self.name = name
        # The ARN of the RAM role that the DataAgent assumes to access resources in your account. The format is acs:ram::<Alibaba Cloud account UID>:role/<Role name>. The role must allow Simple Log Service to assume it so that the DataAgent can read your data with its permissions. If you call this operation as a RAM user or by assuming a role, the caller must also have the ram:PassRole permission for the role. Otherwise, a 401 error is returned.
        # 
        # This parameter is required.
        self.role_arn = role_arn
        # The system prompt of the DataAgent. It is used to set its role positioning, capability boundaries, and response style.
        self.system_prompt = system_prompt

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.context_models is not None:
            result['contextModels'] = self.context_models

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

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('contextModels') is not None:
            self.context_models = m.get('contextModels')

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

        return self

