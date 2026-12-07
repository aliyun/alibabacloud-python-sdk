# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteSamlIdpMetadataRequest(DaraModel):
    def __init__(
        self,
        business_channel: str = None,
        idp_id: str = None,
    ):
        # The business channel.
        self.business_channel = business_channel
        # The ID of the SAML identity source whose metadata you want to delete.
        self.idp_id = idp_id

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

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessChannel') is not None:
            self.business_channel = m.get('BusinessChannel')

        if m.get('IdpId') is not None:
            self.idp_id = m.get('IdpId')

        return self

