# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AiBasicGuardrailConfig(DaraModel):
    def __init__(
        self,
        display: bool = None,
        response_enabled: bool = None,
        response_mode: str = None,
    ):
        # The read-only display eligibility, which is calculated by the server based on instance capabilities, regional canary releases, and existing configurations. A value of true indicates that the entry can be displayed, and false indicates that it is not displayed. This value does not indicate that the protection is enabled or published successfully. The client does not need to set this value. It is ignored and not saved when passed back.
        self.display = display
        # Specifies whether to enable basic security detection for model responses. A value of true indicates that the detection is enabled, and false indicates that it is disabled. The field is updated only when a Boolean value is explicitly submitted. If the field is omitted or null is passed, the saved value is retained. If this field has not been saved, response detection is enabled by default at runtime. The overall policy is still controlled by the outer enable field.
        self.response_enabled = response_enabled
        # The response detection mode, which only processes the exact string async. The mode is updated only when async is explicitly submitted. Other values, empty strings, null, or omissions do not modify the saved mode. If no mode is saved, x-ai-guard-response-mode is not delivered. async is an example of an optional configuration, not a default value.
        self.response_mode = response_mode

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.display is not None:
            result['display'] = self.display

        if self.response_enabled is not None:
            result['responseEnabled'] = self.response_enabled

        if self.response_mode is not None:
            result['responseMode'] = self.response_mode

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('display') is not None:
            self.display = m.get('display')

        if m.get('responseEnabled') is not None:
            self.response_enabled = m.get('responseEnabled')

        if m.get('responseMode') is not None:
            self.response_mode = m.get('responseMode')

        return self

