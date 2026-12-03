# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_hdr20170925 import models as main_models
from darabonba.model import DaraModel

class DescribeInfrastructuresResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        infrastructures: main_models.DescribeInfrastructuresResponseBodyInfrastructures = None,
        message: str = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        success: bool = None,
        total_count: int = None,
    ):
        # The status code.
        self.code = code
        self.infrastructures = infrastructures
        # The error message.
        self.message = message
        # The page number.
        self.page_number = page_number
        # The number of entries per page.
        self.page_size = page_size
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success
        # The total number of entries.
        self.total_count = total_count

    def validate(self):
        if self.infrastructures:
            self.infrastructures.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.infrastructures is not None:
            result['Infrastructures'] = self.infrastructures.to_map()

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

        if m.get('Infrastructures') is not None:
            temp_model = main_models.DescribeInfrastructuresResponseBodyInfrastructures()
            self.infrastructures = temp_model.from_map(m.get('Infrastructures'))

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

class DescribeInfrastructuresResponseBodyInfrastructures(DaraModel):
    def __init__(
        self,
        infrastructure: List[main_models.DescribeInfrastructuresResponseBodyInfrastructuresInfrastructure] = None,
    ):
        self.infrastructure = infrastructure

    def validate(self):
        if self.infrastructure:
            for v1 in self.infrastructure:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['infrastructure'] = []
        if self.infrastructure is not None:
            for k1 in self.infrastructure:
                result['infrastructure'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.infrastructure = []
        if m.get('infrastructure') is not None:
            for k1 in m.get('infrastructure'):
                temp_model = main_models.DescribeInfrastructuresResponseBodyInfrastructuresInfrastructure()
                self.infrastructure.append(temp_model.from_map(k1))

        return self

class DescribeInfrastructuresResponseBodyInfrastructuresInfrastructure(DaraModel):
    def __init__(
        self,
        errno: str = None,
        infrastructure_id: str = None,
        ip_address: str = None,
        name: str = None,
        status: str = None,
        type: str = None,
    ):
        self.errno = errno
        self.infrastructure_id = infrastructure_id
        self.ip_address = ip_address
        self.name = name
        self.status = status
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.errno is not None:
            result['Errno'] = self.errno

        if self.infrastructure_id is not None:
            result['InfrastructureId'] = self.infrastructure_id

        if self.ip_address is not None:
            result['IpAddress'] = self.ip_address

        if self.name is not None:
            result['Name'] = self.name

        if self.status is not None:
            result['Status'] = self.status

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Errno') is not None:
            self.errno = m.get('Errno')

        if m.get('InfrastructureId') is not None:
            self.infrastructure_id = m.get('InfrastructureId')

        if m.get('IpAddress') is not None:
            self.ip_address = m.get('IpAddress')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

