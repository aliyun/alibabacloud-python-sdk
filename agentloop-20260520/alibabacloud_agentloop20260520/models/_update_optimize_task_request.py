# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from darabonba.model import DaraModel

class UpdateOptimizeTaskRequest(DaraModel):
    def __init__(
        self,
        config: Dict[str, Any] = None,
        expected_update_time: str = None,
        status: str = None,
        client_token: str = None,
    ):
        # The type-specific configurations. Optional prompts for ExperienceMining or SkillOptimize support only inline Markdown. The content is saved to inputs.prompt.content (non-empty UTF-8, up to 16 KiB).
        self.config = config
        # The original updateTime value returned by the most recent task query. If the version has changed, a 409 OptimizeTaskUpdateConflict error is returned.
        self.expected_update_time = expected_update_time
        # Valid values: Enabled, Disabled, and Draft. When a task transitions from Draft to another status, it must pass executable configuration validation. An RSIOptimize task can return to the draft state by submitting Draft and replacing the configuration simultaneously.
        self.status = status
        # The idempotency token.
        self.client_token = client_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.config is not None:
            result['config'] = self.config

        if self.expected_update_time is not None:
            result['expectedUpdateTime'] = self.expected_update_time

        if self.status is not None:
            result['status'] = self.status

        if self.client_token is not None:
            result['clientToken'] = self.client_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('config') is not None:
            self.config = m.get('config')

        if m.get('expectedUpdateTime') is not None:
            self.expected_update_time = m.get('expectedUpdateTime')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        return self

