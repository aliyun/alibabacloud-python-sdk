# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_ecd20200930 import models as main_models
from darabonba.model import DaraModel

class DescribeOfficeSiteIpv6InfoResponseBody(DaraModel):
    def __init__(
        self,
        ipv_6info: main_models.DescribeOfficeSiteIpv6InfoResponseBodyIpv6Info = None,
        request_id: str = None,
    ):
        # The IPv6 gateway and Internet bandwidth configurations of the office network.
        self.ipv_6info = ipv_6info
        # The unique identifier of the request.
        self.request_id = request_id

    def validate(self):
        if self.ipv_6info:
            self.ipv_6info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ipv_6info is not None:
            result['Ipv6Info'] = self.ipv_6info.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Ipv6Info') is not None:
            temp_model = main_models.DescribeOfficeSiteIpv6InfoResponseBodyIpv6Info()
            self.ipv_6info = temp_model.from_map(m.get('Ipv6Info'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class DescribeOfficeSiteIpv6InfoResponseBodyIpv6Info(DaraModel):
    def __init__(
        self,
        bandwidth: int = None,
        internet_charge_type: str = None,
        ipv_6gateway_id: str = None,
    ):
        # The IPv6 Internet bandwidth configured for the office network.
        self.bandwidth = bandwidth
        # The billing method for the IPv6 Internet bandwidth.
        self.internet_charge_type = internet_charge_type
        # The ID of the IPv6 gateway associated with the office network.
        self.ipv_6gateway_id = ipv_6gateway_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bandwidth is not None:
            result['Bandwidth'] = self.bandwidth

        if self.internet_charge_type is not None:
            result['InternetChargeType'] = self.internet_charge_type

        if self.ipv_6gateway_id is not None:
            result['Ipv6GatewayId'] = self.ipv_6gateway_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Bandwidth') is not None:
            self.bandwidth = m.get('Bandwidth')

        if m.get('InternetChargeType') is not None:
            self.internet_charge_type = m.get('InternetChargeType')

        if m.get('Ipv6GatewayId') is not None:
            self.ipv_6gateway_id = m.get('Ipv6GatewayId')

        return self

