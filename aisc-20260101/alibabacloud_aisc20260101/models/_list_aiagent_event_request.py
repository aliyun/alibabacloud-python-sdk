# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ListAIAgentEventRequest(DaraModel):
    def __init__(
        self,
        app_id: str = None,
        app_name: str = None,
        asset_name: str = None,
        asset_type: str = None,
        current_page: int = None,
        infra_instance_id: str = None,
        infra_name: str = None,
        infra_region_id: str = None,
        lang: str = None,
        order: str = None,
        order_by: str = None,
        page_size: int = None,
        resource_directory_account_id: int = None,
        risk_level: str = None,
        risk_name: str = None,
        source: str = None,
        status: str = None,
        status_list: List[str] = None,
        vendor: str = None,
        workspace_id: str = None,
    ):
        # The ID of the agent application.
        self.app_id = app_id
        # Filters the agent list by application name.
        self.app_name = app_name
        # The asset name.
        self.asset_name = asset_name
        # The type of the agent asset. Valid values:
        # - rag
        # - internet
        # - datasets
        # - tool
        # - model
        # - skill
        # - app
        # - identity
        self.asset_type = asset_type
        # The current page number.
        self.current_page = current_page
        # The instance ID of the basic Settings.
        self.infra_instance_id = infra_instance_id
        # The name of the infrastructure.
        self.infra_name = infra_name
        # The region of the infrastructure.
        self.infra_region_id = infra_region_id
        # The language of the notification message. Valid values:
        # 
        # - **zh**: Chinese. This is the default value.
        # - **en**: English.
        self.lang = lang
        # The sort order. Valid values:
        # - asc: ascending order
        # - desc: descending order
        self.order = order
        # The field by which to sort the results. Currently, only sorting by check time is supported.
        self.order_by = order_by
        # The number of entries per page.
        self.page_size = page_size
        # The ID of the member account in the resource directory (Alibaba Cloud account).
        # >You can call the [DescribeMonitorAccounts](https://api.aliyun.com/document/Sas/2018-12-03/DescribeMonitorAccounts) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The risk level of the check item to query. Valid values:
        # 
        # - **high**: High risk.
        # - **medium**: Medium risk.
        # - **low**: Low risk.
        self.risk_level = risk_level
        # The risk name. Fuzzy match is supported.
        self.risk_name = risk_name
        # The event source. Valid values:
        # - cspm
        # - aiguard
        # - SASE
        # - SAS 
        # - Agent-Runtime-Guard
        self.source = source
        # The event status. Valid values:
        # - unhandled: pending
        # - handling: processing
        # - fixed: fixed
        # - ignored: ignored
        # - rescanned: rescanned
        self.status = status
        # The list of statuses.
        self.status_list = status_list
        # The cloud asset vendor. Valid values:
        # - ** DIFY**: DIFY
        # - ** BAILIAN**: BAILIAN
        # - ** VOLCAI**: VOLCAI
        # - ** AGENTRUN**: AGENTRUN
        # - ** PAI**: PAI
        # - ** OpenClaw**: OpenClaw
        self.vendor = vendor
        # The ID of the workspace to which the associated agent belongs. If you specify this parameter, only events in the specified workspace are returned. If you do not specify this parameter, events are not filtered by workspace.
        self.workspace_id = workspace_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_id is not None:
            result['AppId'] = self.app_id

        if self.app_name is not None:
            result['AppName'] = self.app_name

        if self.asset_name is not None:
            result['AssetName'] = self.asset_name

        if self.asset_type is not None:
            result['AssetType'] = self.asset_type

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.infra_instance_id is not None:
            result['InfraInstanceId'] = self.infra_instance_id

        if self.infra_name is not None:
            result['InfraName'] = self.infra_name

        if self.infra_region_id is not None:
            result['InfraRegionId'] = self.infra_region_id

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.order is not None:
            result['Order'] = self.order

        if self.order_by is not None:
            result['OrderBy'] = self.order_by

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.risk_level is not None:
            result['RiskLevel'] = self.risk_level

        if self.risk_name is not None:
            result['RiskName'] = self.risk_name

        if self.source is not None:
            result['Source'] = self.source

        if self.status is not None:
            result['Status'] = self.status

        if self.status_list is not None:
            result['StatusList'] = self.status_list

        if self.vendor is not None:
            result['Vendor'] = self.vendor

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppId') is not None:
            self.app_id = m.get('AppId')

        if m.get('AppName') is not None:
            self.app_name = m.get('AppName')

        if m.get('AssetName') is not None:
            self.asset_name = m.get('AssetName')

        if m.get('AssetType') is not None:
            self.asset_type = m.get('AssetType')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('InfraInstanceId') is not None:
            self.infra_instance_id = m.get('InfraInstanceId')

        if m.get('InfraName') is not None:
            self.infra_name = m.get('InfraName')

        if m.get('InfraRegionId') is not None:
            self.infra_region_id = m.get('InfraRegionId')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('Order') is not None:
            self.order = m.get('Order')

        if m.get('OrderBy') is not None:
            self.order_by = m.get('OrderBy')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('RiskLevel') is not None:
            self.risk_level = m.get('RiskLevel')

        if m.get('RiskName') is not None:
            self.risk_name = m.get('RiskName')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('StatusList') is not None:
            self.status_list = m.get('StatusList')

        if m.get('Vendor') is not None:
            self.vendor = m.get('Vendor')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

