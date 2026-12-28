# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListAgentlessRiskUuidRequest(DaraModel):
    def __init__(
        self,
        current_page: int = None,
        instance_id: str = None,
        instance_name: str = None,
        internet_ip: str = None,
        intranet_ip: str = None,
        lang: str = None,
        machine_name: str = None,
        page_size: int = None,
        resource_directory_account_id: int = None,
        risk: bool = None,
        target_name: str = None,
        target_type: int = None,
    ):
        # The page number of the current page for the paging query.
        self.current_page = current_page
        # The ID of the asset instance.
        self.instance_id = instance_id
        # The name of the asset instance.
        self.instance_name = instance_name
        # The public IP address of the asset to query.
        self.internet_ip = internet_ip
        # The private IP address of the asset to query.
        self.intranet_ip = intranet_ip
        # The language of the report. Valid values:
        # 
        # - `zh`: Chinese.
        # - `en`: English.
        # 
        # If this parameter is not specified or is left empty, the report is returned in Chinese by default.
        self.lang = lang
        # The instance name.
        self.machine_name = machine_name
        # The maximum number of entries to return on each page for the paging query.
        self.page_size = page_size
        # The ID of the member account in the Resource Directory (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain the value of this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # Specifies whether risks exist. Valid values:
        # 
        # - **true**: Risks exist.
        # - **false**: No risks exist.
        self.risk = risk
        # The name of the scan target.
        self.target_name = target_name
        # The object type of the scan target. Valid values:
        # 
        # - **1**: server snapshot
        # - **2**: server image
        # - **3**: user snapshot
        # - **4**: custom image
        self.target_type = target_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.instance_name is not None:
            result['InstanceName'] = self.instance_name

        if self.internet_ip is not None:
            result['InternetIp'] = self.internet_ip

        if self.intranet_ip is not None:
            result['IntranetIp'] = self.intranet_ip

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.machine_name is not None:
            result['MachineName'] = self.machine_name

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.risk is not None:
            result['Risk'] = self.risk

        if self.target_name is not None:
            result['TargetName'] = self.target_name

        if self.target_type is not None:
            result['TargetType'] = self.target_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('InstanceName') is not None:
            self.instance_name = m.get('InstanceName')

        if m.get('InternetIp') is not None:
            self.internet_ip = m.get('InternetIp')

        if m.get('IntranetIp') is not None:
            self.intranet_ip = m.get('IntranetIp')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('MachineName') is not None:
            self.machine_name = m.get('MachineName')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Risk') is not None:
            self.risk = m.get('Risk')

        if m.get('TargetName') is not None:
            self.target_name = m.get('TargetName')

        if m.get('TargetType') is not None:
            self.target_type = m.get('TargetType')

        return self

