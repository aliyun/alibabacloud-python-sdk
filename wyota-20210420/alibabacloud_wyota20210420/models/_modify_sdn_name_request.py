# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifySdnNameRequest(DaraModel):
    def __init__(
        self,
        name: str = None,
        office_site_id: str = None,
        office_site_region: str = None,
        sdn_id: str = None,
    ):
        # The name of the virtual private line.
        self.name = name
        # The ID of the workspace.
        self.office_site_id = office_site_id
        # The region of the workspace.
        self.office_site_region = office_site_region
        # The ID of the virtual private line.
        self.sdn_id = sdn_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['Name'] = self.name

        if self.office_site_id is not None:
            result['OfficeSiteId'] = self.office_site_id

        if self.office_site_region is not None:
            result['OfficeSiteRegion'] = self.office_site_region

        if self.sdn_id is not None:
            result['SdnId'] = self.sdn_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('OfficeSiteId') is not None:
            self.office_site_id = m.get('OfficeSiteId')

        if m.get('OfficeSiteRegion') is not None:
            self.office_site_region = m.get('OfficeSiteRegion')

        if m.get('SdnId') is not None:
            self.sdn_id = m.get('SdnId')

        return self

