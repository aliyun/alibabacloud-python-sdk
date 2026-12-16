# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class PushDeviceNotificationShrinkRequest(DaraModel):
    def __init__(
        self,
        tenant_info_shrink: str = None,
        body_shrink: str = None,
    ):
        # Identity information.
        self.tenant_info_shrink = tenant_info_shrink
        # Input parameter object for message push.
        self.body_shrink = body_shrink

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tenant_info_shrink is not None:
            result['TenantInfo'] = self.tenant_info_shrink

        if self.body_shrink is not None:
            result['body'] = self.body_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TenantInfo') is not None:
            self.tenant_info_shrink = m.get('TenantInfo')

        if m.get('body') is not None:
            self.body_shrink = m.get('body')

        return self

