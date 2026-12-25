# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListCriteriaStrategyRequest(DaraModel):
    def __init__(
        self,
        cluster_id: str = None,
        image_name: str = None,
        label: str = None,
        namespace: str = None,
        resource_directory_account_id: int = None,
        strategy_name: str = None,
    ):
        # The cluster ID.
        # > You can call the [DescribeGroupedContainerInstances](~~DescribeGroupedContainerInstances~~) operation to query this value.
        # 
        # You must specify at least one of the following parameters: ClusterId, StrategyName, Namespace, ImageName, and Label. If none of these parameters are specified, the service returns HTTP 400 with the error code -101 and the error message "Param Not Null or Empty".
        self.cluster_id = cluster_id
        # The name of the image.
        # > You can call the [GetOpaClusterImageList](~~GetOpaClusterImageList~~) operation to query this value.
        self.image_name = image_name
        # The container label.
        # > You can call the [GetOpaClusterLabelList](~~GetOpaClusterLabelList~~) operation to query this value.
        self.label = label
        # The namespace of the cluster.
        # > You can call the [GetOpaClusterNamespaceList](~~GetOpaClusterNamespaceList~~) operation to query this value.
        self.namespace = namespace
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The name of the container proactive defense rule.
        self.strategy_name = strategy_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cluster_id is not None:
            result['ClusterId'] = self.cluster_id

        if self.image_name is not None:
            result['ImageName'] = self.image_name

        if self.label is not None:
            result['Label'] = self.label

        if self.namespace is not None:
            result['Namespace'] = self.namespace

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.strategy_name is not None:
            result['StrategyName'] = self.strategy_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClusterId') is not None:
            self.cluster_id = m.get('ClusterId')

        if m.get('ImageName') is not None:
            self.image_name = m.get('ImageName')

        if m.get('Label') is not None:
            self.label = m.get('Label')

        if m.get('Namespace') is not None:
            self.namespace = m.get('Namespace')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('StrategyName') is not None:
            self.strategy_name = m.get('StrategyName')

        return self

