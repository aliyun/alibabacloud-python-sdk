# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyIdpStatusRequest(DaraModel):
    def __init__(
        self,
        business_channel: str = None,
        idp_id: str = None,
        status: int = None,
    ):
        # The channel.
        self.business_channel = business_channel
        # The ID of the identity source.
        self.idp_id = idp_id
        # The new status of the identity source.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.business_channel is not None:
            result['BusinessChannel'] = self.business_channel

        if self.idp_id is not None:
            result['IdpId'] = self.idp_id

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessChannel') is not None:
            self.business_channel = m.get('BusinessChannel')

        if m.get('IdpId') is not None:
            self.idp_id = m.get('IdpId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

