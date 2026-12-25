# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AddCloudVendorTrialConfigRequest(DaraModel):
    def __init__(
        self,
        auth_id: int = None,
        auth_info: str = None,
        resource_directory_account_id: int = None,
        vendor: str = None,
    ):
        # The unique ID of the AccessKey.
        # > You can call the [DescribeCloudVendorAccountAKList](~~DescribeCloudVendorAccountAKList~~) operation to obtain the AuthId.
        # > -
        # 
        # This parameter is required.
        self.auth_id = auth_id
        # The multi-cloud configuration information:
        # - *AWS*: Specify the sqsQueueName and sqsRegion parameters.
        # - *Tencent Cloud*: Specify the kafkaUserName, kafkaBootstrapServers, and kafkaTopic parameters.
        # 
        # This parameter is required.
        self.auth_info = auth_info
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The cloud asset vendor. Valid values:
        # 
        # - **Tencent**: Tencent Cloud
        # - **HUAWEICLOUD**: HUAWEI CLOUD
        # - **Azure**: Azure
        # - **AWS**: AWS
        # - **VOLCENGINE**: Volcengine
        # - **google**: Google Cloud
        # - **CHAITIN**: Chaitin Tech
        # - **FORTINET**: Fortinet
        # - **THREATBOOK**: ThreatBook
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

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Vendor') is not None:
            self.vendor = m.get('Vendor')

        return self

