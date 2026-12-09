# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeProtectionGroupsRequest(DaraModel):
    def __init__(
        self,
        directions: str = None,
        group_id: str = None,
        name: str = None,
        page_number: int = None,
        page_size: int = None,
        remote_cloud_id: str = None,
        replication_types: str = None,
        site_pair_id: str = None,
        site_pair_types: str = None,
        statuses: str = None,
    ):
        # Filters protection groups by replication direction. You can specify multiple values separated by commas or use a JSON array string. Valid values:
        # - FORWARD: Forward replication from production to disaster recovery.
        # - REVERSED: Reverse replication from disaster recovery to production.
        self.directions = directions
        # The ID of the protection group.
        self.group_id = group_id
        # The name of the protection group. The name must be 2 to 128 characters in length.
        self.name = name
        # The page number of the current page in a paging query. Default value: 1.
        self.page_number = page_number
        # The Settings of the number of entries per page in a paging query. Default value: 10.
        self.page_size = page_size
        # The ID of the peer cloud site.
        self.remote_cloud_id = remote_cloud_id
        # Filters protection groups by replication technology type. You can specify multiple values separated by commas or use a JSON array string. Valid values:
        # - hdr_ebs: Cloud disk asynchronous replication.
        # - hdr_cdp: Continuous replication.
        self.replication_types = replication_types
        # The site pair ID.
        self.site_pair_id = site_pair_id
        # Filters protection groups by disaster recovery type. You can specify multiple values separated by commas or use a JSON array string. Valid values:
        # - zone2zone: Cross-zone disaster recovery.
        # - cloud2cloud: Cross-region disaster recovery.
        # - cross2cloud: Cross-cloud disaster recovery.
        # - onpremise2cloud: On-premises to Alibaba Cloud.
        self.site_pair_types = site_pair_types
        # Filters protection groups by status. You can specify multiple values separated by commas or use a JSON array string. For more information about valid values, see the description of the Status field for protection groups.
        self.statuses = statuses

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.directions is not None:
            result['Directions'] = self.directions

        if self.group_id is not None:
            result['GroupId'] = self.group_id

        if self.name is not None:
            result['Name'] = self.name

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.remote_cloud_id is not None:
            result['RemoteCloudId'] = self.remote_cloud_id

        if self.replication_types is not None:
            result['ReplicationTypes'] = self.replication_types

        if self.site_pair_id is not None:
            result['SitePairId'] = self.site_pair_id

        if self.site_pair_types is not None:
            result['SitePairTypes'] = self.site_pair_types

        if self.statuses is not None:
            result['Statuses'] = self.statuses

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Directions') is not None:
            self.directions = m.get('Directions')

        if m.get('GroupId') is not None:
            self.group_id = m.get('GroupId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RemoteCloudId') is not None:
            self.remote_cloud_id = m.get('RemoteCloudId')

        if m.get('ReplicationTypes') is not None:
            self.replication_types = m.get('ReplicationTypes')

        if m.get('SitePairId') is not None:
            self.site_pair_id = m.get('SitePairId')

        if m.get('SitePairTypes') is not None:
            self.site_pair_types = m.get('SitePairTypes')

        if m.get('Statuses') is not None:
            self.statuses = m.get('Statuses')

        return self

