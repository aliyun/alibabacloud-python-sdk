# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class StopSyncRequest(DaraModel):
    def __init__(
        self,
        ad_domain: str = None,
        business_channel: str = None,
        idp_id: str = None,
        office_site_id: str = None,
    ):
        # The enterprise AD domain name.
        self.ad_domain = ad_domain
        # The channel.
        self.business_channel = business_channel
        # The ID of the identity provider.
        self.idp_id = idp_id
        # The ID of the office network.
        self.office_site_id = office_site_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ad_domain is not None:
            result['AdDomain'] = self.ad_domain

        if self.business_channel is not None:
            result['BusinessChannel'] = self.business_channel

        if self.idp_id is not None:
            result['IdpId'] = self.idp_id

        if self.office_site_id is not None:
            result['OfficeSiteId'] = self.office_site_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AdDomain') is not None:
            self.ad_domain = m.get('AdDomain')

        if m.get('BusinessChannel') is not None:
            self.business_channel = m.get('BusinessChannel')

        if m.get('IdpId') is not None:
            self.idp_id = m.get('IdpId')

        if m.get('OfficeSiteId') is not None:
            self.office_site_id = m.get('OfficeSiteId')

        return self

