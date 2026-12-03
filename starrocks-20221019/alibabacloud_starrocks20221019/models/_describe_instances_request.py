# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_starrocks20221019 import models as main_models
from darabonba.model import DaraModel

class DescribeInstancesRequest(DaraModel):
    def __init__(
        self,
        instance_id: str = None,
        instance_name: str = None,
        instance_status: str = None,
        page_number: int = None,
        page_size: int = None,
        region_id: str = None,
        resource_group_id: str = None,
        tag: List[main_models.DescribeInstancesRequestTag] = None,
    ):
        # The instance ID.
        self.instance_id = instance_id
        # The instance name.
        self.instance_name = instance_name
        # The instance status used for retrieval. Separate multiple statuses with commas. Valid values:
        # <ul>
        # <li>unpaid: Pending payment.</li>
        # <li>paid: Paid.</li>
        # <li>creating: Starting.</li>
        # <li>running: Running.</li>
        # <li>updating: Updating.</li>
        # <li>disable: Unavailable.</li>
        # <li>deleting: Releasing.</li>
        # <li>scaling_out: Scaling out.</li>
        # <li>scaling_in: Scaling in.</li>
        # <li>scaling_up: Scaling up.</li>
        # <li>scaling_down: Scaling down.</li>
        # <li>upgrading: Upgrading the version.</li>
        # <li>modifying_config: Updating the configuration.</li>
        # <li>enable_public_network: Enabling the public network.</li>
        # <li>disable_public_network: Disabling the public network.</li>
        # <li>convert_from_trial_to_official: Upgrading the instance edition.</li>
        # <li>restarting: Restarting the cluster.</li>
        # <li>migration_cluster_to_serverless: Migrating the cluster.</li>
        # <li>actively_disabled: Stopped.</li>
        # <li>enabling: Resuming.</li>
        # <li>agent_creating: Creating the agent.</li>
        # <li>agent_scaling_up: Scaling up the agent.</li>
        # </ul>
        self.instance_status = instance_status
        # The page number.
        self.page_number = page_number
        # The number of entries per page in a paging query.
        self.page_size = page_size
        # The region ID of the instance.
        self.region_id = region_id
        # The resource group ID.
        self.resource_group_id = resource_group_id
        # The list of tags.
        self.tag = tag

    def validate(self):
        if self.tag:
            for v1 in self.tag:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.instance_name is not None:
            result['InstanceName'] = self.instance_name

        if self.instance_status is not None:
            result['InstanceStatus'] = self.instance_status

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        result['Tag'] = []
        if self.tag is not None:
            for k1 in self.tag:
                result['Tag'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('InstanceName') is not None:
            self.instance_name = m.get('InstanceName')

        if m.get('InstanceStatus') is not None:
            self.instance_status = m.get('InstanceStatus')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        self.tag = []
        if m.get('Tag') is not None:
            for k1 in m.get('Tag'):
                temp_model = main_models.DescribeInstancesRequestTag()
                self.tag.append(temp_model.from_map(k1))

        return self

class DescribeInstancesRequestTag(DaraModel):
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
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

