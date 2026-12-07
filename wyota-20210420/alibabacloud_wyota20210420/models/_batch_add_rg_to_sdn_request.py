# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class BatchAddRgToSdnRequest(DaraModel):
    def __init__(
        self,
        office_site_id: str = None,
        office_site_region: str = None,
        resource_group_id_json_list: str = None,
        resource_group_name_json_list: str = None,
    ):
        # The workspace ID.
        self.office_site_id = office_site_id
        # The region of the workspace.
        self.office_site_region = office_site_region
        # The list of resource group IDs.
        self.resource_group_id_json_list = resource_group_id_json_list
        # The list of resource group names.
        self.resource_group_name_json_list = resource_group_name_json_list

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

        if self.resource_group_id_json_list is not None:
            result['ResourceGroupIdJsonList'] = self.resource_group_id_json_list

        if self.resource_group_name_json_list is not None:
            result['ResourceGroupNameJsonList'] = self.resource_group_name_json_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OfficeSiteId') is not None:
            self.office_site_id = m.get('OfficeSiteId')

        if m.get('OfficeSiteRegion') is not None:
            self.office_site_region = m.get('OfficeSiteRegion')

        if m.get('ResourceGroupIdJsonList') is not None:
            self.resource_group_id_json_list = m.get('ResourceGroupIdJsonList')

        if m.get('ResourceGroupNameJsonList') is not None:
            self.resource_group_name_json_list = m.get('ResourceGroupNameJsonList')

        return self

