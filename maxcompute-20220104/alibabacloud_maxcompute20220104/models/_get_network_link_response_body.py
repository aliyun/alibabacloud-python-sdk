# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class GetNetworkLinkResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetNetworkLinkResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The business data of the network connectivity.
        self.data = data
        # The error code returned when the request fails.
        self.error_code = error_code
        # The error message returned when the request fails.
        self.error_msg = error_msg
        # The HTTP status code of the request.
        self.http_code = http_code
        # The unique identifier of the API request. You can use this ID to troubleshoot issues.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.error_code is not None:
            result['errorCode'] = self.error_code

        if self.error_msg is not None:
            result['errorMsg'] = self.error_msg

        if self.http_code is not None:
            result['httpCode'] = self.http_code

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.GetNetworkLinkResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')

        if m.get('httpCode') is not None:
            self.http_code = m.get('httpCode')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class GetNetworkLinkResponseBodyData(DaraModel):
    def __init__(
        self,
        create_time: int = None,
        name: str = None,
        passthrough_properties: main_models.GetNetworkLinkResponseBodyDataPassthroughProperties = None,
        region: str = None,
        reverseaccess_properties: main_models.GetNetworkLinkResponseBodyDataReverseaccessProperties = None,
        status: str = None,
        type: str = None,
        vpc_id: str = None,
    ):
        # The creation time of the network connectivity. The value is a UNIX timestamp in milliseconds.
        self.create_time = create_time
        # The name of the network connectivity.
        self.name = name
        # The network configurations of the passthrough network connectivity, including the vSwitch and security group.
        self.passthrough_properties = passthrough_properties
        # The region ID of the network connectivity.
        self.region = region
        # The configurations of the reverse access network connectivity, including the destination address and active zone.
        self.reverseaccess_properties = reverseaccess_properties
        # The current status of the network connectivity.
        self.status = status
        # The type of the network connectivity, such as PASSTHROUGH or reverse access (REVERSEACCESS).
        self.type = type
        # The ID of the VPC associated with the network connectivity.
        self.vpc_id = vpc_id

    def validate(self):
        if self.passthrough_properties:
            self.passthrough_properties.validate()
        if self.reverseaccess_properties:
            self.reverseaccess_properties.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_time is not None:
            result['createTime'] = self.create_time

        if self.name is not None:
            result['name'] = self.name

        if self.passthrough_properties is not None:
            result['passthroughProperties'] = self.passthrough_properties.to_map()

        if self.region is not None:
            result['region'] = self.region

        if self.reverseaccess_properties is not None:
            result['reverseaccessProperties'] = self.reverseaccess_properties.to_map()

        if self.status is not None:
            result['status'] = self.status

        if self.type is not None:
            result['type'] = self.type

        if self.vpc_id is not None:
            result['vpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('passthroughProperties') is not None:
            temp_model = main_models.GetNetworkLinkResponseBodyDataPassthroughProperties()
            self.passthrough_properties = temp_model.from_map(m.get('passthroughProperties'))

        if m.get('region') is not None:
            self.region = m.get('region')

        if m.get('reverseaccessProperties') is not None:
            temp_model = main_models.GetNetworkLinkResponseBodyDataReverseaccessProperties()
            self.reverseaccess_properties = temp_model.from_map(m.get('reverseaccessProperties'))

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('vpcId') is not None:
            self.vpc_id = m.get('vpcId')

        return self

class GetNetworkLinkResponseBodyDataReverseaccessProperties(DaraModel):
    def __init__(
        self,
        target: str = None,
        zone_id: str = None,
    ):
        # The destination IP address or domain name and port for reverse access. Multiple destinations are separated by semicolons.
        self.target = target
        # The active zone ID of the reverse access network connectivity.
        self.zone_id = zone_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.target is not None:
            result['target'] = self.target

        if self.zone_id is not None:
            result['zoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('target') is not None:
            self.target = m.get('target')

        if m.get('zoneId') is not None:
            self.zone_id = m.get('zoneId')

        return self

class GetNetworkLinkResponseBodyDataPassthroughProperties(DaraModel):
    def __init__(
        self,
        security_group: str = None,
        v_switch_id: str = None,
    ):
        # The ID of the security group used by the passthrough connection.
        self.security_group = security_group
        # The ID of the vSwitch used by the passthrough connection.
        self.v_switch_id = v_switch_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.security_group is not None:
            result['securityGroup'] = self.security_group

        if self.v_switch_id is not None:
            result['vSwitchId'] = self.v_switch_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('securityGroup') is not None:
            self.security_group = m.get('securityGroup')

        if m.get('vSwitchId') is not None:
            self.v_switch_id = m.get('vSwitchId')

        return self

