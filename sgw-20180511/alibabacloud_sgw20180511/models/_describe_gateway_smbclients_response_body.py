# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sgw20180511 import models as main_models
from darabonba.model import DaraModel

class DescribeGatewaySMBClientsResponseBody(DaraModel):
    def __init__(
        self,
        client_info_list: main_models.DescribeGatewaySMBClientsResponseBodyClientInfoList = None,
        code: str = None,
        message: str = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        success: bool = None,
        total_count: int = None,
    ):
        self.client_info_list = client_info_list
        # The status code. A status code of 200 indicates that the request is successful.
        self.code = code
        # The request result description.
        self.message = message
        # The page number.
        self.page_number = page_number
        # The number of entries per page.
        self.page_size = page_size
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful. Valid values:
        # 
        # - true: Successful.
        # 
        # - false: Failed.
        self.success = success
        # The total number of SMB clients.
        self.total_count = total_count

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

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientInfoList') is not None:
            temp_model = main_models.DescribeGatewaySMBClientsResponseBodyClientInfoList()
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

        return self

class DescribeGatewaySMBClientsResponseBodyClientInfoList(DaraModel):
    def __init__(
        self,
        client_info: List[main_models.DescribeGatewaySMBClientsResponseBodyClientInfoListClientInfo] = None,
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
                temp_model = main_models.DescribeGatewaySMBClientsResponseBodyClientInfoListClientInfo()
                self.client_info.append(temp_model.from_map(k1))

        return self

class DescribeGatewaySMBClientsResponseBodyClientInfoListClientInfo(DaraModel):
    def __init__(
        self,
        client_ip_addr: str = None,
        group: str = None,
        protocol_version: str = None,
        signing: str = None,
        username: str = None,
    ):
        self.client_ip_addr = client_ip_addr
        self.group = group
        self.protocol_version = protocol_version
        self.signing = signing
        self.username = username

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_ip_addr is not None:
            result['ClientIpAddr'] = self.client_ip_addr

        if self.group is not None:
            result['Group'] = self.group

        if self.protocol_version is not None:
            result['ProtocolVersion'] = self.protocol_version

        if self.signing is not None:
            result['Signing'] = self.signing

        if self.username is not None:
            result['Username'] = self.username

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientIpAddr') is not None:
            self.client_ip_addr = m.get('ClientIpAddr')

        if m.get('Group') is not None:
            self.group = m.get('Group')

        if m.get('ProtocolVersion') is not None:
            self.protocol_version = m.get('ProtocolVersion')

        if m.get('Signing') is not None:
            self.signing = m.get('Signing')

        if m.get('Username') is not None:
            self.username = m.get('Username')

        return self

