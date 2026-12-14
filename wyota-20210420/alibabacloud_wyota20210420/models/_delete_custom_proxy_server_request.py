# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteCustomProxyServerRequest(DaraModel):
    def __init__(
        self,
        office_site_id: str = None,
        office_site_region: str = None,
        proxy_id: str = None,
    ):
        # The ID of the office network where the custom proxy is located.
        self.office_site_id = office_site_id
        # The region ID of the office network where the custom proxy is located.
        self.office_site_region = office_site_region
        # The ID of the proxy.
        self.proxy_id = proxy_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.office_site_id is not None:
            result['OfficeSiteId'] = self.office_site_id

        if self.office_site_region is not None:
            result['OfficeSiteRegion'] = self.office_site_region

        if self.proxy_id is not None:
            result['ProxyId'] = self.proxy_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OfficeSiteId') is not None:
            self.office_site_id = m.get('OfficeSiteId')

        if m.get('OfficeSiteRegion') is not None:
            self.office_site_region = m.get('OfficeSiteRegion')

        if m.get('ProxyId') is not None:
            self.proxy_id = m.get('ProxyId')

        return self

