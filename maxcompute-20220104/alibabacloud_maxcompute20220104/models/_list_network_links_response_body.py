# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class ListNetworkLinksResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListNetworkLinksResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The returned data.
        self.data = data
        # The error code returned when the request fails.
        self.error_code = error_code
        # The error message returned when the request fails.
        self.error_msg = error_msg
        # The HTTP status code of the request.
        self.http_code = http_code
        # The request ID.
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
            temp_model = main_models.ListNetworkLinksResponseBodyData()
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

class ListNetworkLinksResponseBodyData(DaraModel):
    def __init__(
        self,
        network_link_info_list: List[main_models.ListNetworkLinksResponseBodyDataNetworkLinkInfoList] = None,
    ):
        # The list of network link information.
        self.network_link_info_list = network_link_info_list

    def validate(self):
        if self.network_link_info_list:
            for v1 in self.network_link_info_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['networkLinkInfoList'] = []
        if self.network_link_info_list is not None:
            for k1 in self.network_link_info_list:
                result['networkLinkInfoList'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.network_link_info_list = []
        if m.get('networkLinkInfoList') is not None:
            for k1 in m.get('networkLinkInfoList'):
                temp_model = main_models.ListNetworkLinksResponseBodyDataNetworkLinkInfoList()
                self.network_link_info_list.append(temp_model.from_map(k1))

        return self

class ListNetworkLinksResponseBodyDataNetworkLinkInfoList(DaraModel):
    def __init__(
        self,
        create_time: int = None,
        name: str = None,
        passthrough_properties: main_models.ListNetworkLinksResponseBodyDataNetworkLinkInfoListPassthroughProperties = None,
        region: str = None,
        reverseaccess_properties: main_models.ListNetworkLinksResponseBodyDataNetworkLinkInfoListReverseaccessProperties = None,
        status: str = None,
        type: str = None,
        vpc_id: str = None,
    ):
        # The creation time of the network connectivity. The value is a UNIX timestamp in milliseconds.
        self.create_time = create_time
        # The name of the network link.
        self.name = name
        # The network configuration of the pass-through network connectivity, including the vSwitch and security group. To retrieve this configuration, invoke GetNetworkLink.
        self.passthrough_properties = passthrough_properties
        # The region ID.
        self.region = region
        # The configuration of the reverse access network connectivity, including the destination address and active zone. To retrieve this configuration, invoke GetNetworkLink.
        self.reverseaccess_properties = reverseaccess_properties
        # The status.
        self.status = status
        # The network type.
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
            temp_model = main_models.ListNetworkLinksResponseBodyDataNetworkLinkInfoListPassthroughProperties()
            self.passthrough_properties = temp_model.from_map(m.get('passthroughProperties'))

        if m.get('region') is not None:
            self.region = m.get('region')

        if m.get('reverseaccessProperties') is not None:
            temp_model = main_models.ListNetworkLinksResponseBodyDataNetworkLinkInfoListReverseaccessProperties()
            self.reverseaccess_properties = temp_model.from_map(m.get('reverseaccessProperties'))

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('vpcId') is not None:
            self.vpc_id = m.get('vpcId')

        return self

class ListNetworkLinksResponseBodyDataNetworkLinkInfoListReverseaccessProperties(DaraModel):
    def __init__(
        self,
        target: str = None,
        zone_id: str = None,
    ):
        # The destination IP address or domain name and port for reverse access. Multiple destinations are separated by semicolons.
        self.target = target
        # The zone ID.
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

class ListNetworkLinksResponseBodyDataNetworkLinkInfoListPassthroughProperties(DaraModel):
    def __init__(
        self,
        security_group: str = None,
        v_switch_id: str = None,
    ):
        # The security group in the selected VPC.
        self.security_group = security_group
        # The vSwitch ID.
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

