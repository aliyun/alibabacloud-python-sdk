# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_vpc20160428 import models as main_models
from darabonba.model import DaraModel

class GetAvailableVSwitchCidrResponseBody(DaraModel):
    def __init__(
        self,
        available_cidrs: List[main_models.GetAvailableVSwitchCidrResponseBodyAvailableCidrs] = None,
        request_id: str = None,
        total_count: str = None,
    ):
        # The list of available vSwitch CIDR blocks.
        self.available_cidrs = available_cidrs
        # The request ID.
        self.request_id = request_id
        # The total number of entries.
        self.total_count = total_count

    def validate(self):
        if self.available_cidrs:
            for v1 in self.available_cidrs:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['AvailableCidrs'] = []
        if self.available_cidrs is not None:
            for k1 in self.available_cidrs:
                result['AvailableCidrs'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.available_cidrs = []
        if m.get('AvailableCidrs') is not None:
            for k1 in m.get('AvailableCidrs'):
                temp_model = main_models.GetAvailableVSwitchCidrResponseBodyAvailableCidrs()
                self.available_cidrs.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class GetAvailableVSwitchCidrResponseBodyAvailableCidrs(DaraModel):
    def __init__(
        self,
        cidr_block: str = None,
        ipam_scope_id: str = None,
    ):
        # The available vSwitch CIDR block.
        self.cidr_block = cidr_block
        # The instance ID of the IPAM applicable scope.
        # 
        # If the specified VPC is in an IPAM applicable scope where vSwitch conflict detection is enabled, this information is included in the response.
        self.ipam_scope_id = ipam_scope_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cidr_block is not None:
            result['CidrBlock'] = self.cidr_block

        if self.ipam_scope_id is not None:
            result['IpamScopeId'] = self.ipam_scope_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CidrBlock') is not None:
            self.cidr_block = m.get('CidrBlock')

        if m.get('IpamScopeId') is not None:
            self.ipam_scope_id = m.get('IpamScopeId')

        return self

