# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ecd20210602 import models as main_models
from darabonba.model import DaraModel

class ListGlobalDesktopRuleRelResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        desktops: List[main_models.ListGlobalDesktopRuleRelResponseBodyDesktops] = None,
        http_status_code: int = None,
        message: str = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        success: bool = None,
        total_count: int = None,
    ):
        # The execution result.
        self.code = code
        # The details of the cloud desktops.
        self.desktops = desktops
        # The HTTP status code.
        self.http_status_code = http_status_code
        # The error message.
        self.message = message
        # The page number of the current page in a paging query.
        self.page_number = page_number
        # The maximum number of entries to return per page in a paging query.
        self.page_size = page_size
        # The request ID.
        self.request_id = request_id
        # Indicates whether the operation is successful.
        self.success = success
        # The total number of queried entries.
        self.total_count = total_count

    def validate(self):
        if self.desktops:
            for v1 in self.desktops:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        result['Desktops'] = []
        if self.desktops is not None:
            for k1 in self.desktops:
                result['Desktops'].append(k1.to_map() if k1 else None)

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['Message'] = self.message

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        self.desktops = []
        if m.get('Desktops') is not None:
            for k1 in m.get('Desktops'):
                temp_model = main_models.ListGlobalDesktopRuleRelResponseBodyDesktops()
                self.desktops.append(temp_model.from_map(k1))

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListGlobalDesktopRuleRelResponseBodyDesktops(DaraModel):
    def __init__(
        self,
        bind_status: str = None,
        can_operate: bool = None,
        cpu: int = None,
        desktop_id: str = None,
        desktop_name: str = None,
        desktop_status: str = None,
        gpu_memory: int = None,
        memory: int = None,
        os_type: str = None,
        region_id: str = None,
        resource_group_id: str = None,
        resource_group_name: str = None,
    ):
        # The binding status.
        self.bind_status = bind_status
        # Indicates whether the cloud desktop is operable.
        self.can_operate = can_operate
        # The number of vCPUs.
        self.cpu = cpu
        # The ID of the cloud desktop.
        self.desktop_id = desktop_id
        # The name of the cloud desktop.
        self.desktop_name = desktop_name
        # The status of the cloud desktop.
        self.desktop_status = desktop_status
        # The GPU memory of the cloud desktop.
        self.gpu_memory = gpu_memory
        # The memory of the cloud desktop.
        self.memory = memory
        # The type of the operating system.
        self.os_type = os_type
        # The region ID.
        self.region_id = region_id
        # The ID of the WUYING resource group.
        self.resource_group_id = resource_group_id
        # The name of the resource group.
        self.resource_group_name = resource_group_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bind_status is not None:
            result['BindStatus'] = self.bind_status

        if self.can_operate is not None:
            result['CanOperate'] = self.can_operate

        if self.cpu is not None:
            result['Cpu'] = self.cpu

        if self.desktop_id is not None:
            result['DesktopId'] = self.desktop_id

        if self.desktop_name is not None:
            result['DesktopName'] = self.desktop_name

        if self.desktop_status is not None:
            result['DesktopStatus'] = self.desktop_status

        if self.gpu_memory is not None:
            result['GpuMemory'] = self.gpu_memory

        if self.memory is not None:
            result['Memory'] = self.memory

        if self.os_type is not None:
            result['OsType'] = self.os_type

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.resource_group_name is not None:
            result['ResourceGroupName'] = self.resource_group_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BindStatus') is not None:
            self.bind_status = m.get('BindStatus')

        if m.get('CanOperate') is not None:
            self.can_operate = m.get('CanOperate')

        if m.get('Cpu') is not None:
            self.cpu = m.get('Cpu')

        if m.get('DesktopId') is not None:
            self.desktop_id = m.get('DesktopId')

        if m.get('DesktopName') is not None:
            self.desktop_name = m.get('DesktopName')

        if m.get('DesktopStatus') is not None:
            self.desktop_status = m.get('DesktopStatus')

        if m.get('GpuMemory') is not None:
            self.gpu_memory = m.get('GpuMemory')

        if m.get('Memory') is not None:
            self.memory = m.get('Memory')

        if m.get('OsType') is not None:
            self.os_type = m.get('OsType')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('ResourceGroupName') is not None:
            self.resource_group_name = m.get('ResourceGroupName')

        return self

