# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class CreateBackupPolicyShrinkRequest(DaraModel):
    def __init__(
        self,
        name: str = None,
        policy_shrink: str = None,
        policy_region_id: str = None,
        policy_version: str = None,
        resource_directory_account_id: int = None,
        select_type: str = None,
        server_type: str = None,
        uuid_list: List[str] = None,
    ):
        # The name of the anti-ransomware policy to create.
        # 
        # This parameter is required.
        self.name = name
        # - **IsDefault**: The type of the anti-ransomware policy to create. Valid values:
        #     - **1**: recommended policy
        #     - **0**: custom policy
        # - **Include**: The file types to protect. To protect all file types, set this parameter to [].
        # - **Source**: The server directories to protect. To protect all directories, set this parameter to [].
        # - **ExcludeSystemPath**: Specifies whether to exclude the specified directories. To exclude the directories, set this parameter to **true**. If you do not want to exclude the directories, you do not need to set this parameter.
        # - **Exclude**: The specified directories for protection. If you do not specify directories, set this parameter to [].
        # - **Schedule**: The execution time and interval of the data backup task. We recommend that you specify a time during off-peak hours and avoid exact hours. Examples:
        #     - Example 1: I|1583216092|P21D indicates that the data backup starts at 14:14:52 on March 3, 2020, and the execution interval of the backup policy is 3 weeks.
        #     - Example 2: I|1583216092|PT24H indicates that the data backup starts at 14:14:52 on March 3, 2020, and the execution interval of the backup policy is 24 hours.
        # - **Retention**: The retention period of the backup data. Unit: days. A value of 7 indicates 1 week, 365 indicates 1 year, and -1 indicates permanent retention.
        # - **SpeedLimiter**: The bandwidth limit for the backup network. Example: 0:24:30720 indicates that the bandwidth limit for the backup network is 30 MByte/s from 00:00 to 24:00.
        # - **UseVss**: Specifies whether to enable the Volume Shadow Copy Service (VSS) feature for Windows. Valid values:
        #     - **true**: enabled
        #     - **false**: disabled
        # 
        # > The VSS feature is available only for Windows. Enabling this feature effectively reduces backup failures caused by file occupation by processes. We recommend that you enable this feature. After you enable this feature, file backup is not supported for disks in exFAT or FAT32 format.
        # 
        # This parameter is required.
        self.policy_shrink = policy_shrink
        # The region ID of the server that is not deployed on Alibaba Cloud.
        # 
        # > You can call the [DescribeSupportRegion](~~DescribeSupportRegion~~) operation to query the regions supported by the anti-ransomware feature, and then select a supported region that is closest to the region where your non-Alibaba Cloud server is deployed.
        # 
        # This parameter is required when the ServerType parameter is set to OUT_CLOUD.
        self.policy_region_id = policy_region_id
        # The version of the anti-ransomware policy. Set the value to **2.0.0**.
        # 
        # This parameter is required.
        self.policy_version = policy_version
        self.resource_directory_account_id = resource_directory_account_id
        # The asset selection method. Valid values:
        # - **ALL_MACHINE**: all assets
        # > If you want to protect all assets of the specified server type, set this parameter to **ALL_MACHINE**. In this case, the **UuidList** parameter does not take effect. You can create only one policy that covers all assets of the same server type.
        self.select_type = select_type
        # The server type. Valid values:
        # - **ALIYUN**: Alibaba Cloud server
        # - **OUT_CLOUD**: server that is not deployed on Alibaba Cloud
        # - **TRIPARTITE**: simple application server
        self.server_type = server_type
        # Specifies the UUIDs of the servers to protect.
        self.uuid_list = uuid_list

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['Name'] = self.name

        if self.policy_shrink is not None:
            result['Policy'] = self.policy_shrink

        if self.policy_region_id is not None:
            result['PolicyRegionId'] = self.policy_region_id

        if self.policy_version is not None:
            result['PolicyVersion'] = self.policy_version

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.select_type is not None:
            result['SelectType'] = self.select_type

        if self.server_type is not None:
            result['ServerType'] = self.server_type

        if self.uuid_list is not None:
            result['UuidList'] = self.uuid_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Policy') is not None:
            self.policy_shrink = m.get('Policy')

        if m.get('PolicyRegionId') is not None:
            self.policy_region_id = m.get('PolicyRegionId')

        if m.get('PolicyVersion') is not None:
            self.policy_version = m.get('PolicyVersion')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('SelectType') is not None:
            self.select_type = m.get('SelectType')

        if m.get('ServerType') is not None:
            self.server_type = m.get('ServerType')

        if m.get('UuidList') is not None:
            self.uuid_list = m.get('UuidList')

        return self

