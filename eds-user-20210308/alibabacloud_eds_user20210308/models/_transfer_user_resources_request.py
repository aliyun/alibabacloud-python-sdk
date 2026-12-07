# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class TransferUserResourcesRequest(DaraModel):
    def __init__(
        self,
        business_channel: str = None,
        source_user: str = None,
        target_user: str = None,
    ):
        # The channel.
        self.business_channel = business_channel
        # The identifier of the user from whom resources are transferred.
        self.source_user = source_user
        # The identifier of the user who accepts the resources.
        self.target_user = target_user

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.business_channel is not None:
            result['BusinessChannel'] = self.business_channel

        if self.source_user is not None:
            result['SourceUser'] = self.source_user

        if self.target_user is not None:
            result['TargetUser'] = self.target_user

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessChannel') is not None:
            self.business_channel = m.get('BusinessChannel')

        if m.get('SourceUser') is not None:
            self.source_user = m.get('SourceUser')

        if m.get('TargetUser') is not None:
            self.target_user = m.get('TargetUser')

        return self

