# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_starrocks20221019 import models as main_models
from darabonba.model import DaraModel

class DescribeNodeGroupsRequest(DaraModel):
    def __init__(
        self,
        cluster_id: str = None,
        include_storage_volume_ids: bool = None,
        page_number: int = None,
        page_size: int = None,
        component_type: str = None,
        instance_id: str = None,
        node_group_ids: List[str] = None,
        node_group_name: str = None,
        status: str = None,
        tags: List[main_models.DescribeNodeGroupsRequestTags] = None,
    ):
        # The instance ID.
        self.cluster_id = cluster_id
        # Specifies whether to query the IDs of storage volumes bound to a specified KV compute group. This parameter takes effect only when a single KV compute group is specified in NodeGroupIds.
        self.include_storage_volume_ids = include_storage_volume_ids
        # The page number for paging. Default value: 1.
        self.page_number = page_number
        # The number of entries per page for paging. Default value: 10.
        self.page_size = page_size
        # The compute group type. Valid values:
        # 
        # - FE
        # - BE
        # - CN
        # - OBSERVER
        # - AGENT
        self.component_type = component_type
        # **[Deprecated]** The instance ID.
        self.instance_id = instance_id
        # The list of compute group IDs to query.
        self.node_group_ids = node_group_ids
        # The compute group name.
        self.node_group_name = node_group_name
        # The compute group status. Valid values:
        # 
        # - UNPAID: Unpaid.
        # - PAID: Paid.
        # - CREATING_FAILED: Creation failed.
        # - CREATING: Creating.
        # - RUNNING: Running.
        # - MODIFYING_CONFIG: Modifying configurations.
        # - MODIFYING_TIMEZONE: Modifying the time zone.
        # - ELASTIC_SCALING_OUT: Elastically scaling out.
        # - ELASTIC_SCALING_IN: Elastically scaling in.
        # - SCALING_OUT: Scaling out.
        # - RESTARTING: Restarting.
        # - SCALING_IN: Scaling in.
        # - SCALING_UP: Scaling up.
        # - SCALING_DOWN: Scaling down.
        # - UPGRADING: Upgrading.
        # - ENABLE_PUBLIC_NETWORK: Enabling public network access.
        # - DISABLE_PUBLIC_NETWORK: Disabling public network access.
        # - SWITCH_AZ: Switching zones.
        # - DISABLE: Disabled.
        # - DELETING: Deleting.
        # - DELETED: Deleted.
        self.status = status
        # The list of tags.
        self.tags = tags

    def validate(self):
        if self.tags:
            for v1 in self.tags:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cluster_id is not None:
            result['ClusterId'] = self.cluster_id

        if self.include_storage_volume_ids is not None:
            result['IncludeStorageVolumeIds'] = self.include_storage_volume_ids

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.component_type is not None:
            result['componentType'] = self.component_type

        if self.instance_id is not None:
            result['instanceId'] = self.instance_id

        if self.node_group_ids is not None:
            result['nodeGroupIds'] = self.node_group_ids

        if self.node_group_name is not None:
            result['nodeGroupName'] = self.node_group_name

        if self.status is not None:
            result['status'] = self.status

        result['tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['tags'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClusterId') is not None:
            self.cluster_id = m.get('ClusterId')

        if m.get('IncludeStorageVolumeIds') is not None:
            self.include_storage_volume_ids = m.get('IncludeStorageVolumeIds')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('componentType') is not None:
            self.component_type = m.get('componentType')

        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')

        if m.get('nodeGroupIds') is not None:
            self.node_group_ids = m.get('nodeGroupIds')

        if m.get('nodeGroupName') is not None:
            self.node_group_name = m.get('nodeGroupName')

        if m.get('status') is not None:
            self.status = m.get('status')

        self.tags = []
        if m.get('tags') is not None:
            for k1 in m.get('tags'):
                temp_model = main_models.DescribeNodeGroupsRequestTags()
                self.tags.append(temp_model.from_map(k1))

        return self

class DescribeNodeGroupsRequestTags(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key.
        self.key = key
        # The tag value.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['key'] = self.key

        if self.value is not None:
            result['value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('key') is not None:
            self.key = m.get('key')

        if m.get('value') is not None:
            self.value = m.get('value')

        return self

