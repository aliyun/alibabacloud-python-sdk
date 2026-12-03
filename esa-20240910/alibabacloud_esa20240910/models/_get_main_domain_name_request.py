# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetMainDomainNameRequest(DaraModel):
    def __init__(
        self,
        site_name: str = None,
    ):
        # The name of the site. Set the value to the name of a site that is added to Edge Security Acceleration (ESA) within the current account. You can call the [ListSites](~~ListSites~~) operation to query site names. If the site does not exist, the operation returns a 404 SiteNotFound error.
        # 
        # This parameter is required.
        self.site_name = site_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.site_name is not None:
            result['SiteName'] = self.site_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('SiteName') is not None:
            self.site_name = m.get('SiteName')

        return self

