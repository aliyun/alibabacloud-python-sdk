# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_smc20190601 import models as main_models
from darabonba.model import DaraModel

class DescribeSourceServersRequest(DaraModel):
    def __init__(
        self,
        job_id: str = None,
        name: str = None,
        owner_id: int = None,
        page_number: int = None,
        page_size: int = None,
        related_job_type: List[str] = None,
        resource_group_id: str = None,
        resource_owner_account: str = None,
        source_id: List[str] = None,
        state: str = None,
        tag: List[main_models.DescribeSourceServersRequestTag] = None,
        workgroup_id: str = None,
    ):
        # The ID of the migration job.
        self.job_id = job_id
        # The name of the migration source. The name must be 2 to 128 characters in length, and must start with a letter or a Chinese character. It cannot start with http:// or https://. It can contain digits, colons (:), underscores (_), and hyphens (-).
        # 
        # Default value: empty.
        self.name = name
        self.owner_id = owner_id
        # The page number of the returned migration source list. Pages start from page 1.
        # 
        # Default value: 1.
        self.page_number = page_number
        # The paging Settings for the number of entries to return on each page in a paged query. Maximum value: 50.
        # 
        # Default value: 10.
        self.page_size = page_size
        # The type of the associated job.
        self.related_job_type = related_job_type
        # The ID of the resource group.
        self.resource_group_id = resource_group_id
        self.resource_owner_account = resource_owner_account
        # The IDs of the migration sources. You can specify multiple IDs.
        self.source_id = source_id
        # The status of the migration source. Valid values:
        # 
        # - Unavailable: The migration source is unavailable, including offline and error states.
        # - Available: The migration source is online.
        # - InUse: The migration source is being migrated.
        # - Deleting: The migration source is being deleted.
        self.state = state
        # The tags.
        self.tag = tag
        # The ID of the workgroup.
        self.workgroup_id = workgroup_id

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
        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.name is not None:
            result['Name'] = self.name

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.related_job_type is not None:
            result['RelatedJobType'] = self.related_job_type

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.source_id is not None:
            result['SourceId'] = self.source_id

        if self.state is not None:
            result['State'] = self.state

        result['Tag'] = []
        if self.tag is not None:
            for k1 in self.tag:
                result['Tag'].append(k1.to_map() if k1 else None)

        if self.workgroup_id is not None:
            result['WorkgroupId'] = self.workgroup_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RelatedJobType') is not None:
            self.related_job_type = m.get('RelatedJobType')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('SourceId') is not None:
            self.source_id = m.get('SourceId')

        if m.get('State') is not None:
            self.state = m.get('State')

        self.tag = []
        if m.get('Tag') is not None:
            for k1 in m.get('Tag'):
                temp_model = main_models.DescribeSourceServersRequestTag()
                self.tag.append(temp_model.from_map(k1))

        if m.get('WorkgroupId') is not None:
            self.workgroup_id = m.get('WorkgroupId')

        return self

class DescribeSourceServersRequestTag(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key of the Server Migration Center (SMC) resource. Valid values of N: 1 to 20.
        # 
        # The tag key cannot be an empty string. The tag key can be up to 64 characters in length. It cannot start with aliyun or acs:, and cannot contain http:// or https://.
        self.key = key
        # The tag value of the SMC resource. Valid values of N: 1 to 20.
        # 
        # The tag value can be an empty string. The tag value can be up to 64 characters in length, and cannot contain http:// or https://.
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

