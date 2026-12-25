# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyCloudVendorTrialConfigRequest(DaraModel):
    def __init__(
        self,
        auth_id: int = None,
        auth_info: str = None,
        delete_trail: bool = None,
        resource_directory_account_id: int = None,
        vendor: str = None,
    ):
        # The ID of the ActionTrail configuration to be modified.
        # > You can query the ID by calling [DescribeCloudVendorAccountAKList](~~DescribeCloudVendorAccountAKList~~).
        # 
        # This parameter is required.
        self.auth_id = auth_id
        # The multi-cloud configuration information. Specify the following parameters based on the vendor:
        # - AWS: sqsQueueName and sqsRegion
        # - Tencent: kafkaUserName, kafkaBootstrapServers, and kafkaTopic
        self.auth_info = auth_info
        # Specifies whether to delete the ActionTrail configuration. Valid values:
        # - true: Deletes the configuration.
        # - false: Does not delete the configuration.
        self.delete_trail = delete_trail
        # The ID of the member account in the resource directory (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The cloud asset vendor. Valid values:
        # 
        # - **Tencent**: Tencent Cloud
        # - **AWS**: AWS
        # 
        # This parameter is required.
        self.vendor = vendor

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auth_id is not None:
            result['AuthId'] = self.auth_id

        if self.auth_info is not None:
            result['AuthInfo'] = self.auth_info

        if self.delete_trail is not None:
            result['DeleteTrail'] = self.delete_trail

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.vendor is not None:
            result['Vendor'] = self.vendor

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuthId') is not None:
            self.auth_id = m.get('AuthId')

        if m.get('AuthInfo') is not None:
            self.auth_info = m.get('AuthInfo')

        if m.get('DeleteTrail') is not None:
            self.delete_trail = m.get('DeleteTrail')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Vendor') is not None:
            self.vendor = m.get('Vendor')

        return self

