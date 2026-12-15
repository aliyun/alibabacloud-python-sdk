# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class UpdateDataAgentRequest(DaraModel):
    def __init__(
        self,
        context_models: List[str] = None,
        description: str = None,
        display_name: str = None,
        role_arn: str = None,
        system_prompt: str = None,
    ):
        # The list of names of context models associated with the DataAgent. This parameter is required and must contain at least one context model. The update performs a full replacement. The list submitted in this request becomes the complete set of associations after the update.
        # 
        # This parameter is required.
        self.context_models = context_models
        # The description of the DataAgent. It is used to describe its scope of responsibilities and applicable scenarios. It is only for display and search purposes and does not affect runtime behavior. If this parameter is not passed or an empty string is passed, the description is cleared. The keyword parameter in the list operation performs a fuzzy match with this description.
        self.description = description
        # The display name, which can be up to 256 characters in length and can contain Chinese characters. **This operation performs a full replacement: omitting this field is equivalent to passing an empty string, which clears the existing display name**. To retain the existing display name, submit it together with its original value.
        self.display_name = display_name
        # The ARN of the RAM role assumed by DataAgent to access resources in your account. The format is acs:ram::&lt;Alibaba Cloud account ID&gt;:role/&lt;role name&gt;. This parameter is required. If you call this operation as a RAM user or by assuming a role, the caller must also have the ram:PassRole permission on this role. Otherwise, a 401 error is returned.
        # 
        # This parameter is required.
        self.role_arn = role_arn
        # The system prompt of the DataAgent. It is used to set its role positioning, capability boundaries, and response style. If this parameter is not passed or an empty string is passed, the system prompt is cleared.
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

        if m.get('roleArn') is not None:
            self.role_arn = m.get('roleArn')

        if m.get('systemPrompt') is not None:
            self.system_prompt = m.get('systemPrompt')

        return self

