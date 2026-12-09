# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_hbr20170908 import models as main_models
from darabonba.model import DaraModel

class DescribeBackupJobs2Request(DaraModel):
    def __init__(
        self,
        edition: str = None,
        filters: List[main_models.DescribeBackupJobs2RequestFilters] = None,
        page_number: int = None,
        page_size: int = None,
        sort_direction: str = None,
        source_type: str = None,
    ):
        # The edition type. Valid values: BASIC and STANDARD. Default value: STANDARD.
        self.edition = edition
        # The key-value pairs in the query filter.
        self.filters = filters
        # The page number. Pages start from 1. Default value: 1.
        self.page_number = page_number
        # The number of entries per page. Minimum value: 1. Maximum value: 99. Default value: 10.
        self.page_size = page_size
        # The sort direction. Valid values:
        # 
        # - **ASCEND**: Ascending order.
        # - **DESCEND**: Descending order. This is the default value.
        self.sort_direction = sort_direction
        # The data source type. Valid values:
        # 
        # - **ECS_FILE**: ECS File Backup.
        # - **OSS**: Alibaba Cloud OSS.
        # - **NAS**: Alibaba Cloud NAS.
        # - **OTS**: Alibaba Cloud OTS.
        # - **UDM_ECS**: ECS instances.
        # - **UDM_ECS_DISK**: Cloud disk backup sub-nodes for ECS instance backups.
        # - **COMMON_NAS**: General NAS data sources, including archive NAS data sources and on-premises NAS data sources. You must use the Values parameter of Filters to specify the data source type.
        # - **File**: On-premises File Backup.
        # - **SYNC**: Data synchronization.
        # - **COMMON_FILE_SYSTEM**: CPFS backup with agents.
        # - **CPFS**: Agentless CPFS backup.
        self.source_type = source_type

    def validate(self):
        if self.filters:
            for v1 in self.filters:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.edition is not None:
            result['Edition'] = self.edition

        result['Filters'] = []
        if self.filters is not None:
            for k1 in self.filters:
                result['Filters'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.sort_direction is not None:
            result['SortDirection'] = self.sort_direction

        if self.source_type is not None:
            result['SourceType'] = self.source_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Edition') is not None:
            self.edition = m.get('Edition')

        self.filters = []
        if m.get('Filters') is not None:
            for k1 in m.get('Filters'):
                temp_model = main_models.DescribeBackupJobs2RequestFilters()
                self.filters.append(temp_model.from_map(k1))

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('SortDirection') is not None:
            self.sort_direction = m.get('SortDirection')

        if m.get('SourceType') is not None:
            self.source_type = m.get('SourceType')

        return self

class DescribeBackupJobs2RequestFilters(DaraModel):
    def __init__(
        self,
        key: str = None,
        operator: str = None,
        values: List[str] = None,
    ):
        # The key in the query filter. Valid values:
        # 
        # - **RegionId**: The region ID.
        # - **PlanId**: The backup plan ID.
        # - **JobId**: The backup job ID.
        # - **VaultId**: The vault ID.
        # - **InstanceId**: The ECS instance ID.
        # - **Bucket**: The OSS bucket name.
        # - **FileSystemId**: The file system ID.
        # - **Status**: The job status.
        # - **CreatedTime**: The start time of the job.
        # - **CompleteTime**: The end time of the job.
        # - **InstanceName**: The Tablestore instance name.
        # - **BackupType**: The backup job type. This parameter is required only when SourceType is set to COMMON_NAS.
        # - **ParentId**: The ID of the parent job. This parameter is required when you query subtasks. For example, when SourceType is set to UDM_ECS_DISK, you must specify the ID of a UDM_ECS job.
        self.key = key
        # The matching mode. Default value: IN. This parameter specifies the matching operator for the key and value in the filter. Valid values:
        # 
        # - **EQUAL**: Equal to.
        # - **NOT_EQUAL**: Not equal to.
        # - **GREATER_THAN**: Greater than.
        # - **GREATER_THAN_OR_EQUAL**: Greater than or equal to.
        # - **LESS_THAN**: Less than.
        # - **LESS_THAN_OR_EQUAL**: Less than or equal to.
        # - **BETWEEN**: Between. The value is a JSON array in the `[lower bound, upper bound]` format.
        # - **IN**: In. The value is an array.
        # 
        # > When you use **CompleteTime** as the key, the IN operator is not supported.
        self.operator = operator
        # The values of the query filter.
        self.values = values

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.operator is not None:
            result['Operator'] = self.operator

        if self.values is not None:
            result['Values'] = self.values

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Operator') is not None:
            self.operator = m.get('Operator')

        if m.get('Values') is not None:
            self.values = m.get('Values')

        return self

