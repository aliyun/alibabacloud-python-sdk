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
        # Filters by the replication direction of the protection group. Separate multiple values with commas. A JSON array string is also supported. Valid values:
        # - FORWARD: forward replication (from production to disaster recovery)
        # - REVERSED: reverse replication (from disaster recovery to production)
        self.directions = directions
        # The ID of the protection group.
        self.group_id = group_id
        # The name of the protection group. The name must be 2 to 128 characters in length.
        self.name = name
        # The page number of the current page in a paged query. Default value: 1.
        self.page_number = page_number
        # The number of entries to return on each page in a paged query. Default value: 10.
        self.page_size = page_size
        # The ID of the peer cloud site.
        self.remote_cloud_id = remote_cloud_id
        # Filters by replication technology type. Separate multiple values with commas. A JSON array string is also supported. Valid values:
        # - hdr_ebs: cloud disk asynchronous replication disaster recovery
        # - hdr_cdp: continuous replication disaster recovery
        self.replication_types = replication_types
        # The site pair ID.
        self.site_pair_id = site_pair_id
        # Filters by disaster recovery type. Separate multiple values with commas. A JSON array string is also supported. Valid values:
        # - zone2zone: cross-zone disaster recovery
        # - cloud2cloud: cross-region disaster recovery
        # - cross2cloud: cross-cloud disaster recovery
        # - onpremise2cloud: on-premises to Alibaba Cloud
        self.site_pair_types = site_pair_types
        # Filters by the status of the protection group. Separate multiple values with commas. A JSON array string is also supported. For more information about valid values, see the description of the Status field for protection groups.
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

