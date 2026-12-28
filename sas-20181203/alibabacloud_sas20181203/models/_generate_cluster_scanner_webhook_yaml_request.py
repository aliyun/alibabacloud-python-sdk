# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GenerateClusterScannerWebhookYamlRequest(DaraModel):
    def __init__(
        self,
        cluster_id: str = None,
        resource_directory_account_id: int = None,
        webhook_open: int = None,
    ):
        # The ID of the container cluster.
        # > You can invoke the [DescribeGroupedContainerInstances](~~DescribeGroupedContainerInstances~~) operation to obtain this parameter from the ClusterId field.
        # > Note: This parameter only supports the ClusterId of container service ACK clusters. Self-managed Kubernetes clusters or clusters registered by using the GenerateK8sAccessInfo operation are not supported by this operation. You can invoke the DescribeContainerServiceK8sClusters operation to query active ACK clusters.
        # 
        # This parameter is required.
        self.cluster_id = cluster_id
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # Specifies whether the incremental scan switch is enabled. Valid values:
        # - **0**: Disabled.
        # - **1**: Enabled.
        self.webhook_open = webhook_open

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cluster_id is not None:
            result['ClusterId'] = self.cluster_id

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.webhook_open is not None:
            result['WebhookOpen'] = self.webhook_open

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClusterId') is not None:
            self.cluster_id = m.get('ClusterId')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('WebhookOpen') is not None:
            self.webhook_open = m.get('WebhookOpen')

        return self

