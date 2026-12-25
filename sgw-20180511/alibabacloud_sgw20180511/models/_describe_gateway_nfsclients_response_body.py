# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sgw20180511 import models as main_models
from darabonba.model import DaraModel

class DescribeGatewayNFSClientsResponseBody(DaraModel):
    def __init__(
        self,
        client_info_list: main_models.DescribeGatewayNFSClientsResponseBodyClientInfoList = None,
        code: str = None,
        message: str = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        success: bool = None,
        total_count: int = None,
        version_3enabled: bool = None,
        version_40enabled: bool = None,
        version_41enabled: bool = None,
    ):
        self.client_info_list = client_info_list
        # The status code. The status code 200 indicates that the request was successful.
        self.code = code
        # The returned message.
        self.message = message
        # The page number of the returned page.
        self.page_number = page_number
        # The number of entries returned per page.
        self.page_size = page_size
        # The ID of the request.
        self.request_id = request_id
        # Indicates whether the request was successful. Valid values:
        # 
        # - true: The request was successful.
        # - false: The request failed.
        self.success = success
        # The total number of clients.
        self.total_count = total_count
        # Indicates whether the gateway supports NFS v3 mounts. Valid values:
        # 
        # - true: The gateway supports NFS v3 mounts.
        # - false: The gateway does not support NFS v3 mounts.
        self.version_3enabled = version_3enabled
        # Indicates whether the gateway supports NFS v4.0 mounts. Valid values:
        # 
        # - true: The gateway supports NFS v4.0 mounts.
        # - false: The gateway does not support NFS v4.0 mounts.
        self.version_40enabled = version_40enabled
        # Indicates whether the gateway supports NFS v4.1 mounts. Valid values:
        # 
        # - true: The gateway supports NFS v4.1 mounts.
        # - false: The gateway does not support NFS v4.1 mounts.
        self.version_41enabled = version_41enabled

    def validate(self):
        if self.client_info_list:
            self.client_info_list.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_info_list is not None:
            result['ClientInfoList'] = self.client_info_list.to_map()

        if self.code is not None:
            result['Code'] = self.code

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

        if self.version_3enabled is not None:
            result['Version3Enabled'] = self.version_3enabled

        if self.version_40enabled is not None:
            result['Version40Enabled'] = self.version_40enabled

        if self.version_41enabled is not None:
            result['Version41Enabled'] = self.version_41enabled

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientInfoList') is not None:
            temp_model = main_models.DescribeGatewayNFSClientsResponseBodyClientInfoList()
            self.client_info_list = temp_model.from_map(m.get('ClientInfoList'))

        if m.get('Code') is not None:
            self.code = m.get('Code')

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

        if m.get('Version3Enabled') is not None:
            self.version_3enabled = m.get('Version3Enabled')

        if m.get('Version40Enabled') is not None:
            self.version_40enabled = m.get('Version40Enabled')

        if m.get('Version41Enabled') is not None:
            self.version_41enabled = m.get('Version41Enabled')

        return self

class DescribeGatewayNFSClientsResponseBodyClientInfoList(DaraModel):
    def __init__(
        self,
        client_info: List[main_models.DescribeGatewayNFSClientsResponseBodyClientInfoListClientInfo] = None,
    ):
        self.client_info = client_info

    def validate(self):
        if self.client_info:
            for v1 in self.client_info:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ClientInfo'] = []
        if self.client_info is not None:
            for k1 in self.client_info:
                result['ClientInfo'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.client_info = []
        if m.get('ClientInfo') is not None:
            for k1 in m.get('ClientInfo'):
                temp_model = main_models.DescribeGatewayNFSClientsResponseBodyClientInfoListClientInfo()
                self.client_info.append(temp_model.from_map(k1))

        return self

class DescribeGatewayNFSClientsResponseBodyClientInfoListClientInfo(DaraModel):
    def __init__(
        self,
        client_ip_addr: str = None,
        has_nfsv_3: bool = None,
        has_nfsv_40: bool = None,
        has_nfsv_41: bool = None,
    ):
        self.client_ip_addr = client_ip_addr
        self.has_nfsv_3 = has_nfsv_3
        self.has_nfsv_40 = has_nfsv_40
        self.has_nfsv_41 = has_nfsv_41

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_ip_addr is not None:
            result['ClientIpAddr'] = self.client_ip_addr

        if self.has_nfsv_3 is not None:
            result['HasNFSv3'] = self.has_nfsv_3

        if self.has_nfsv_40 is not None:
            result['HasNFSv40'] = self.has_nfsv_40

        if self.has_nfsv_41 is not None:
            result['HasNFSv41'] = self.has_nfsv_41

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientIpAddr') is not None:
            self.client_ip_addr = m.get('ClientIpAddr')

        if m.get('HasNFSv3') is not None:
            self.has_nfsv_3 = m.get('HasNFSv3')

        if m.get('HasNFSv40') is not None:
            self.has_nfsv_40 = m.get('HasNFSv40')

        if m.get('HasNFSv41') is not None:
            self.has_nfsv_41 = m.get('HasNFSv41')

        return self

