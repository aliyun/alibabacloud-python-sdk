# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteK8sAccessInfoRequest(DaraModel):
    def __init__(
        self,
        aliyun_yundun_gateway_api_name: str = None,
        aliyun_yundun_gateway_pop_name: str = None,
        aliyun_yundun_gateway_project_name: str = None,
        cluster_id: str = None,
        id: int = None,
        resource_directory_account_id: int = None,
    ):
        # **[Deprecated]** This parameter is deprecated. You can ignore it.
        self.aliyun_yundun_gateway_api_name = aliyun_yundun_gateway_api_name
        # **[Deprecated]** This parameter is deprecated. You can ignore it.
        self.aliyun_yundun_gateway_pop_name = aliyun_yundun_gateway_pop_name
        # **[Deprecated]** This parameter is deprecated. You can ignore it.
        self.aliyun_yundun_gateway_project_name = aliyun_yundun_gateway_project_name
        # Both the directory cluster ID and the record ID are required to delete a multi-cloud installation. If omitted, the legacy self-managed path is retained.
        self.cluster_id = cluster_id
        # The default value generated for Kubernetes access. You can obtain the ID by calling the [GenerateK8sAccessInfo](https://help.aliyun.com/document_detail/2623602.html) operation.
        # 
        # This parameter is required.
        self.id = id
        # The ID of the member account in the resource directory (Alibaba Cloud account).
        # > Invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.aliyun_yundun_gateway_api_name is not None:
            result['AliyunYundunGatewayApiName'] = self.aliyun_yundun_gateway_api_name

        if self.aliyun_yundun_gateway_pop_name is not None:
            result['AliyunYundunGatewayPopName'] = self.aliyun_yundun_gateway_pop_name

        if self.aliyun_yundun_gateway_project_name is not None:
            result['AliyunYundunGatewayProjectName'] = self.aliyun_yundun_gateway_project_name

        if self.cluster_id is not None:
            result['ClusterId'] = self.cluster_id

        if self.id is not None:
            result['Id'] = self.id

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AliyunYundunGatewayApiName') is not None:
            self.aliyun_yundun_gateway_api_name = m.get('AliyunYundunGatewayApiName')

        if m.get('AliyunYundunGatewayPopName') is not None:
            self.aliyun_yundun_gateway_pop_name = m.get('AliyunYundunGatewayPopName')

        if m.get('AliyunYundunGatewayProjectName') is not None:
            self.aliyun_yundun_gateway_project_name = m.get('AliyunYundunGatewayProjectName')

        if m.get('ClusterId') is not None:
            self.cluster_id = m.get('ClusterId')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

