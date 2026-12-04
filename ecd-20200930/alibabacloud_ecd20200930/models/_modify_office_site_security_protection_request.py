# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ModifyOfficeSiteSecurityProtectionRequest(DaraModel):
    def __init__(
        self,
        office_site_ids: List[str] = None,
        security_protection: str = None,
    ):
        # The list of office network IDs.
        # 
        # This parameter is required.
        self.office_site_ids = office_site_ids
        # The Network Security Protection Settings for the office network.
        # 
        # This parameter is required.
        self.security_protection = security_protection

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.office_site_ids is not None:
            result['OfficeSiteIds'] = self.office_site_ids

        if self.security_protection is not None:
            result['SecurityProtection'] = self.security_protection

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OfficeSiteIds') is not None:
            self.office_site_ids = m.get('OfficeSiteIds')

        if m.get('SecurityProtection') is not None:
            self.security_protection = m.get('SecurityProtection')

        return self

