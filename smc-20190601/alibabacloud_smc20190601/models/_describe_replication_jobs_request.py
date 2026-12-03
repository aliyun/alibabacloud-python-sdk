# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_smc20190601 import models as main_models
from darabonba.model import DaraModel

class DescribeReplicationJobsRequest(DaraModel):
    def __init__(
        self,
        business_status: str = None,
        instance_id: List[str] = None,
        job_id: List[str] = None,
        job_type: int = None,
        name: str = None,
        owner_id: int = None,
        page_number: int = None,
        page_size: int = None,
        region_id: str = None,
        resource_group_id: str = None,
        resource_owner_account: str = None,
        source_id: List[str] = None,
        status: str = None,
        tag: List[main_models.DescribeReplicationJobsRequestTag] = None,
    ):
        # The business status of the migration task. Valid values:
        # 
        # - Preparing: Preparing.
        # - Syncing: Synchronizing.
        # - Processing: Processing.
        # - Cleaning: Cleaning.
        self.business_status = business_status
        # The instance IDs.
        self.instance_id = instance_id
        # The IDs of the migration tasks. Maximum value of N: 50.
        self.job_id = job_id
        # The type of the migration task. Valid values:
        # 
        # - 0: Server migration.
        # - 1: Operating system migration.
        # - 2: Cross-zone migration.
        # - 3: VMware agentless migration.
        self.job_type = job_type
        # The name of the migration task.
        self.name = name
        self.owner_id = owner_id
        # The page number of the migration task list in the returned result. Pages start from 1.
        # 
        # Default value: 1.
        self.page_number = page_number
        # The paging settings for the number of entries per page in a paged query. Maximum value: 50.
        # 
        # Default value: 10.
        self.page_size = page_size
        # The ID of the destination Alibaba Cloud region to which the migration source is migrated.
        # 
        # For example, if you want to migrate a source server to the China (Hangzhou) region, set RegionId to `cn-hangzhou`. You can call the [DescribeRegions](https://help.aliyun.com/document_detail/25609.html) operation to query the most recent region list.
        self.region_id = region_id
        # The ID of the resource group.
        self.resource_group_id = resource_group_id
        self.resource_owner_account = resource_owner_account
        # The IDs of the migration sources. Maximum value of N: 50.
        self.source_id = source_id
        # The main status of the migration task. Valid values:
        # 
        # - Ready: Not started.
        # - Running: Running.
        # - Stopped: Paused.
        # - InError: Error.
        # - Finished: Completed.
        # - Waiting: Waiting.
        # - Expired: Expired.
        # - Deleting: Deleting.
        self.status = status
        # The tags that are added to Server Migration Center (SMC) resources.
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
        if self.business_status is not None:
            result['BusinessStatus'] = self.business_status

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.job_type is not None:
            result['JobType'] = self.job_type

        if self.name is not None:
            result['Name'] = self.name

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.source_id is not None:
            result['SourceId'] = self.source_id

        if self.status is not None:
            result['Status'] = self.status

        result['Tag'] = []
        if self.tag is not None:
            for k1 in self.tag:
                result['Tag'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessStatus') is not None:
            self.business_status = m.get('BusinessStatus')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('JobType') is not None:
            self.job_type = m.get('JobType')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('SourceId') is not None:
            self.source_id = m.get('SourceId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        self.tag = []
        if m.get('Tag') is not None:
            for k1 in m.get('Tag'):
                temp_model = main_models.DescribeReplicationJobsRequestTag()
                self.tag.append(temp_model.from_map(k1))

        return self

class DescribeReplicationJobsRequestTag(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The key of the tag that is added to an SMC resource. Valid values of N: 1 to 20.
        # 
        # The tag key can be an empty string. The tag key can be up to 64 characters in length and cannot contain http:// or https://.
        self.key = key
        # The value of the tag that is added to an SMC resource. Valid values of N: 1 to 20.
        # 
        # The tag value can be an empty string. The tag value can be up to 64 characters in length and cannot contain http:// or https://.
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

