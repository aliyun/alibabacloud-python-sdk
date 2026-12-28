# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class DescribeBackupPoliciesResponseBody(DaraModel):
    def __init__(
        self,
        page_info: main_models.DescribeBackupPoliciesResponseBodyPageInfo = None,
        policies: List[main_models.DescribeBackupPoliciesResponseBodyPolicies] = None,
        request_id: str = None,
    ):
        # The pagination information.
        self.page_info = page_info
        # The details of the mitigation policy.
        self.policies = policies
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.page_info:
            self.page_info.validate()
        if self.policies:
            for v1 in self.policies:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page_info is not None:
            result['PageInfo'] = self.page_info.to_map()

        result['Policies'] = []
        if self.policies is not None:
            for k1 in self.policies:
                result['Policies'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PageInfo') is not None:
            temp_model = main_models.DescribeBackupPoliciesResponseBodyPageInfo()
            self.page_info = temp_model.from_map(m.get('PageInfo'))

        self.policies = []
        if m.get('Policies') is not None:
            for k1 in m.get('Policies'):
                temp_model = main_models.DescribeBackupPoliciesResponseBodyPolicies()
                self.policies.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class DescribeBackupPoliciesResponseBodyPolicies(DaraModel):
    def __init__(
        self,
        client_error_count: int = None,
        client_error_uuid_list: List[str] = None,
        client_status: str = None,
        health_client_count: int = None,
        health_client_uuid_list: List[str] = None,
        id: int = None,
        last_status_sync_time: int = None,
        name: str = None,
        policy: str = None,
        policy_region_id: str = None,
        policy_version: str = None,
        pre_status: str = None,
        remarked_uuid_list: List[str] = None,
        select_type: str = None,
        server_type: str = None,
        service_error_count: int = None,
        service_error_uuid_list: List[str] = None,
        status: str = None,
        upgrade_status: str = None,
        uuid_list: List[str] = None,
    ):
        # The number of errors reported by the anti-ransomware client.
        self.client_error_count = client_error_count
        # The UUIDs of the clients in the **abnormal** state.
        self.client_error_uuid_list = client_error_uuid_list
        # The status of the anti-ransomware client. Valid values:
        # 
        # - **running**: normal
        # 
        # - **exception**: abnormal
        self.client_status = client_status
        # The number of clients in the normal state.
        self.health_client_count = health_client_count
        # The UUIDs of the clients in the **healthy** state.
        self.health_client_uuid_list = health_client_uuid_list
        # The ID of the anti-ransomware mitigation policies.
        self.id = id
        # The latest update time of the status of the anti-ransomware mitigation policies. Unit: milliseconds.
        self.last_status_sync_time = last_status_sync_time
        # The name of the anti-ransomware mitigation policies.
        self.name = name
        # The content of the anti-ransomware protection policy. This parameter is in JSON format. The fields are described as follows:
        # 
        # - **IsDefault**: The type of the protection policy. Valid values:
        #     - **1**: Recommended policy.
        #     - **0**: Custom policy.
        # - **Include**: The file types to protect. To protect all file types, set this parameter to [].
        # - **Source**: The server directories to protect. To protect all directories, set this parameter to [].
        # - **ExcludeSystemPath**: Specifies whether to exclude specified directories. Set this parameter to **true** to exclude the directories. If you do not want to exclude the directories, you do not need to configure this parameter.
        # - **Exclude**: The directories to exclude from protection. If no directories are specified for exclusion, set this parameter to [].
        # - **Schedule**: The execution time and interval of the data backup task. We recommend that you schedule the task during off-peak hours and avoid exact hours. Examples:
        #     - Example 1: I|1583216092|P21D indicates that the data backup starts at 14:14:52 on March 3, 2020, and the backup interval is 3 weeks.
        #     - Example 2: I|1583216092|PT24H indicates that the data backup starts at 14:14:52 on March 3, 2020, and the backup interval is 24 hours.
        # - **Retention**: The retention period of the backup data, in days. A value of 7 indicates 1 week, 365 indicates 1 year, and -1 indicates permanent retention.
        # - **SpeedLimiter**: The bandwidth limit for backup network traffic. For example, 0:24:30720 indicates that the bandwidth limit for backup network traffic is 30 MByte/s from 00:00 to 24:00.
        # - **UseVss**: Specifies whether to enable the Volume Shadow Copy Service (VSS) feature for Windows. Valid values:
        #     - **true**: Enabled.
        #     - **false**: Disabled.
        # 
        # > The VSS feature is available only for Windows systems. Enabling this feature effectively reduces backup failures caused by file occupation by processes. We recommend that you enable this feature. After you enable this feature, file backup is not supported for disks formatted in exFAT or FAT32.
        self.policy = policy
        # The region ID of the backup service selected when the anti-ransomware client is installed on a server that is not provided by Alibaba Cloud.
        self.policy_region_id = policy_region_id
        # The version of the mitigation policies. Valid values:
        # 
        # - 1.0.0
        # - 2.0.0
        self.policy_version = policy_version
        # The previous status of the anti-ransomware mitigation policies. Valid values:
        # 
        # - **enabled**: The mitigation policy is manually enabled.
        # 
        # - **disabled**: The mitigation policy is manually disabled. After the mitigation policy is disabled, running backup nodes are stopped.
        # 
        # - **closed**: The mitigation policy is disabled by the system because the anti-ransomware capacity is exceeded.
        self.pre_status = pre_status
        # The UUIDs of the servers returned after the MachineRemark request parameter is used for retrieval.
        self.remarked_uuid_list = remarked_uuid_list
        # The method used to cover assets. Valid values:
        # 
        # - **ALL_MACHINE**: all assets
        # 
        # > If the policy applies to **all assets**, the value of this parameter is **ALL_MACHINE**.
        self.select_type = select_type
        # The server type. Valid values:
        # 
        # - **OUT_CLOUD**: server that is not provided by Alibaba Cloud
        # - **ALIYUN**: Alibaba Cloud server
        # - **TRIPARTITE**: Simple Application Server
        self.server_type = server_type
        # The number of servers on which data backup is abnormal.
        self.service_error_count = service_error_count
        # The UUIDs of the servers on which data backup is abnormal.
        self.service_error_uuid_list = service_error_uuid_list
        # The status of the anti-ransomware mitigation policies. Valid values:
        # 
        # - **enabled**: The mitigation policy is manually enabled.
        # 
        # - **disabled**: The mitigation policy is manually disabled. After the mitigation policy is disabled, running backup nodes are stopped.
        # 
        # - **closed**: The mitigation policy is disabled by the system because the anti-ransomware capacity is exceeded.
        self.status = status
        # The upgrade status of the policy. Valid values:
        # 
        # - **NotUpgraded**: not upgraded
        # - **Upgrading**: upgrading
        # - **UpgradeFailed**: upgrade failed
        # - **UpgradeSuccess**: upgrade succeeded
        self.upgrade_status = upgrade_status
        # The UUIDs of the servers protected by the anti-ransomware mitigation policies.
        self.uuid_list = uuid_list

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_error_count is not None:
            result['ClientErrorCount'] = self.client_error_count

        if self.client_error_uuid_list is not None:
            result['ClientErrorUuidList'] = self.client_error_uuid_list

        if self.client_status is not None:
            result['ClientStatus'] = self.client_status

        if self.health_client_count is not None:
            result['HealthClientCount'] = self.health_client_count

        if self.health_client_uuid_list is not None:
            result['HealthClientUuidList'] = self.health_client_uuid_list

        if self.id is not None:
            result['Id'] = self.id

        if self.last_status_sync_time is not None:
            result['LastStatusSyncTime'] = self.last_status_sync_time

        if self.name is not None:
            result['Name'] = self.name

        if self.policy is not None:
            result['Policy'] = self.policy

        if self.policy_region_id is not None:
            result['PolicyRegionId'] = self.policy_region_id

        if self.policy_version is not None:
            result['PolicyVersion'] = self.policy_version

        if self.pre_status is not None:
            result['PreStatus'] = self.pre_status

        if self.remarked_uuid_list is not None:
            result['RemarkedUuidList'] = self.remarked_uuid_list

        if self.select_type is not None:
            result['SelectType'] = self.select_type

        if self.server_type is not None:
            result['ServerType'] = self.server_type

        if self.service_error_count is not None:
            result['ServiceErrorCount'] = self.service_error_count

        if self.service_error_uuid_list is not None:
            result['ServiceErrorUuidList'] = self.service_error_uuid_list

        if self.status is not None:
            result['Status'] = self.status

        if self.upgrade_status is not None:
            result['UpgradeStatus'] = self.upgrade_status

        if self.uuid_list is not None:
            result['UuidList'] = self.uuid_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientErrorCount') is not None:
            self.client_error_count = m.get('ClientErrorCount')

        if m.get('ClientErrorUuidList') is not None:
            self.client_error_uuid_list = m.get('ClientErrorUuidList')

        if m.get('ClientStatus') is not None:
            self.client_status = m.get('ClientStatus')

        if m.get('HealthClientCount') is not None:
            self.health_client_count = m.get('HealthClientCount')

        if m.get('HealthClientUuidList') is not None:
            self.health_client_uuid_list = m.get('HealthClientUuidList')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('LastStatusSyncTime') is not None:
            self.last_status_sync_time = m.get('LastStatusSyncTime')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Policy') is not None:
            self.policy = m.get('Policy')

        if m.get('PolicyRegionId') is not None:
            self.policy_region_id = m.get('PolicyRegionId')

        if m.get('PolicyVersion') is not None:
            self.policy_version = m.get('PolicyVersion')

        if m.get('PreStatus') is not None:
            self.pre_status = m.get('PreStatus')

        if m.get('RemarkedUuidList') is not None:
            self.remarked_uuid_list = m.get('RemarkedUuidList')

        if m.get('SelectType') is not None:
            self.select_type = m.get('SelectType')

        if m.get('ServerType') is not None:
            self.server_type = m.get('ServerType')

        if m.get('ServiceErrorCount') is not None:
            self.service_error_count = m.get('ServiceErrorCount')

        if m.get('ServiceErrorUuidList') is not None:
            self.service_error_uuid_list = m.get('ServiceErrorUuidList')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('UpgradeStatus') is not None:
            self.upgrade_status = m.get('UpgradeStatus')

        if m.get('UuidList') is not None:
            self.uuid_list = m.get('UuidList')

        return self

class DescribeBackupPoliciesResponseBodyPageInfo(DaraModel):
    def __init__(
        self,
        count: int = None,
        current_page: int = None,
        page_size: int = None,
        total_count: int = None,
    ):
        # The number of data entries displayed on the current page during paged query paging.
        self.count = count
        # The page number of the returned page.
        self.current_page = current_page
        # The number of backup policy items returned per page during paged queries. Default value: 10, which indicates that 10 backup policy items are returned on each page.
        self.page_size = page_size
        # The total number of backup policies returned.
        self.total_count = total_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.count is not None:
            result['Count'] = self.count

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Count') is not None:
            self.count = m.get('Count')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

