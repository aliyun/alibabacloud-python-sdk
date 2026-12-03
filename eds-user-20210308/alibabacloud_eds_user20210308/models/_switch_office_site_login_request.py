# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SwitchOfficeSiteLoginRequest(DaraModel):
    def __init__(
        self,
        business_channel: str = None,
        enabled: bool = None,
    ):
        # The channel.
        self.business_channel = business_channel
        # Specifies whether to enable the workspace logon feature.
        self.enabled = enabled

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.business_channel is not None:
            result['BusinessChannel'] = self.business_channel

        if self.enabled is not None:
            result['Enabled'] = self.enabled

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessChannel') is not None:
            self.business_channel = m.get('BusinessChannel')

        if m.get('Enabled') is not None:
            self.enabled = m.get('Enabled')

        return self

