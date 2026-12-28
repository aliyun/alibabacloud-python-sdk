# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeWarningMachinesRequest(DaraModel):
    def __init__(
        self,
        cluster_id: str = None,
        container_field_name: str = None,
        container_field_value: str = None,
        current_page: int = None,
        group_id: int = None,
        have_risk: int = None,
        lang: str = None,
        machine_name: str = None,
        page_size: int = None,
        resource_directory_account_id: int = None,
        risk_id: int = None,
        source_ip: str = None,
        strategy_id: int = None,
        target_type: str = None,
        uuids: str = None,
    ):
        # The ID of the container cluster to query.
        # > You can call the [DescribeGroupedContainerInstances](~~DescribeGroupedContainerInstances~~) operation to obtain this parameter.
        self.cluster_id = cluster_id
        # The container search field. Valid values:
        # 
        # - **CONTAINER_ID**: the container ID.
        # - **IMAGE**: the image name.
        # - **NAMESPACE**: the namespace.
        # - **NODE_NAME**: the node name.
        # - **POD_IP**: the pod IP address.
        # - **HOST_IP**: the host IP address.
        # - **INSTANCE_ID**: the instance ID.
        self.container_field_name = container_field_name
        # The value of the container search field.
        self.container_field_value = container_field_value
        # The page number of the page to return. Default value: **1**.
        self.current_page = current_page
        # The ID of the asset group to query.
        # > You can call the [DescribeAllGroups](https://help.aliyun.com/document_detail/130972.html) operation to obtain this parameter.
        self.group_id = group_id
        # Specifies whether risks exist. Valid values:
        # 
        # - **1**: Risks exist.
        # - **0**: No risks exist.
        self.have_risk = have_risk
        # The language of the request and response. Default value: **zh**. Valid values:
        # 
        # - **zh**: Chinese
        # - **en**: English
        self.lang = lang
        # The name of the server on which the baseline check is performed.
        self.machine_name = machine_name
        # The number of server entries to return per page in a paging query. Default value: **10**, which indicates that 10 server entries are returned per page. Maximum value: 100.
        self.page_size = page_size
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The ID of the risk item.
        # 
        # > You can call the [DescribeCheckWarningSummary](~~DescribeCheckWarningSummary~~) operation to obtain the risk item ID.
        # 
        # This parameter is required.
        self.risk_id = risk_id
        # The IP address of the access source.
        self.source_ip = source_ip
        # The ID of the baseline check policy.
        self.strategy_id = strategy_id
        # The query type. Valid values:
        # 
        # - **containerId**: the container ID
        # - **uuid**: the asset ID
        self.target_type = target_type
        # The IDs of the servers on which baseline checks are performed. Separate multiple IDs with commas (,).
        self.uuids = uuids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cluster_id is not None:
            result['ClusterId'] = self.cluster_id

        if self.container_field_name is not None:
            result['ContainerFieldName'] = self.container_field_name

        if self.container_field_value is not None:
            result['ContainerFieldValue'] = self.container_field_value

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.group_id is not None:
            result['GroupId'] = self.group_id

        if self.have_risk is not None:
            result['HaveRisk'] = self.have_risk

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.machine_name is not None:
            result['MachineName'] = self.machine_name

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.risk_id is not None:
            result['RiskId'] = self.risk_id

        if self.source_ip is not None:
            result['SourceIp'] = self.source_ip

        if self.strategy_id is not None:
            result['StrategyId'] = self.strategy_id

        if self.target_type is not None:
            result['TargetType'] = self.target_type

        if self.uuids is not None:
            result['Uuids'] = self.uuids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClusterId') is not None:
            self.cluster_id = m.get('ClusterId')

        if m.get('ContainerFieldName') is not None:
            self.container_field_name = m.get('ContainerFieldName')

        if m.get('ContainerFieldValue') is not None:
            self.container_field_value = m.get('ContainerFieldValue')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('GroupId') is not None:
            self.group_id = m.get('GroupId')

        if m.get('HaveRisk') is not None:
            self.have_risk = m.get('HaveRisk')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('MachineName') is not None:
            self.machine_name = m.get('MachineName')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('RiskId') is not None:
            self.risk_id = m.get('RiskId')

        if m.get('SourceIp') is not None:
            self.source_ip = m.get('SourceIp')

        if m.get('StrategyId') is not None:
            self.strategy_id = m.get('StrategyId')

        if m.get('TargetType') is not None:
            self.target_type = m.get('TargetType')

        if m.get('Uuids') is not None:
            self.uuids = m.get('Uuids')

        return self

