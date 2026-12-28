# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeSnapshotsRequest(DaraModel):
    def __init__(
        self,
        api_version: str = None,
        current_page: int = None,
        is_ali_yun_ecs: str = None,
        machine_region: str = None,
        machine_remark: str = None,
        next_token: str = None,
        page_size: int = None,
        resource_directory_account_id: int = None,
        status_list: str = None,
        uuid: str = None,
    ):
        # The version of the protection policy. Valid values:
        # 
        # - **1.0.0**: Version 1.0.0.
        # - **2.0.0**: Version 2.0.0.
        # 
        # This parameter is required.
        self.api_version = api_version
        # The page number of the page to return. Default value: **1**.
        self.current_page = current_page
        # Specifies whether the server is an Alibaba Cloud ECS instance. Valid values:
        # 
        # - **true**: Yes.
        # - **false**: No.
        self.is_ali_yun_ecs = is_ali_yun_ecs
        # The region where the server resides.
        # 
        # > This parameter is required if the Uuid parameter is not specified.
        self.machine_region = machine_region
        # The name or IP address of the server to query.
        self.machine_remark = machine_remark
        # The token that specifies the starting position of the query. If this parameter is left empty, the query starts from the beginning.
        # 
        # > You do not need to specify this parameter for the first call. The response to the first call contains the NextToken for the second call. The response to each subsequent call contains the NextToken for the next call.
        self.next_token = next_token
        # The maximum number of entries to return on each page in a paging query.
        # 
        # This parameter is required.
        self.page_size = page_size
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The list of recoverable snapshot statuses. Valid values:
        # - **COMPLETE**: Completed.
        # - **PARTIAL_COMPLETE**: Partially successful.
        self.status_list = status_list
        # The UUID of the server to query.
        # > You can call the [DescribeBackupPolicy](~~DescribeBackupPolicy~~) operation to obtain this parameter.
        self.uuid = uuid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.api_version is not None:
            result['ApiVersion'] = self.api_version

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.is_ali_yun_ecs is not None:
            result['IsAliYunEcs'] = self.is_ali_yun_ecs

        if self.machine_region is not None:
            result['MachineRegion'] = self.machine_region

        if self.machine_remark is not None:
            result['MachineRemark'] = self.machine_remark

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.status_list is not None:
            result['StatusList'] = self.status_list

        if self.uuid is not None:
            result['Uuid'] = self.uuid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApiVersion') is not None:
            self.api_version = m.get('ApiVersion')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('IsAliYunEcs') is not None:
            self.is_ali_yun_ecs = m.get('IsAliYunEcs')

        if m.get('MachineRegion') is not None:
            self.machine_region = m.get('MachineRegion')

        if m.get('MachineRemark') is not None:
            self.machine_remark = m.get('MachineRemark')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('StatusList') is not None:
            self.status_list = m.get('StatusList')

        if m.get('Uuid') is not None:
            self.uuid = m.get('Uuid')

        return self

