# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class ListEndpointByRegionResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListEndpointByRegionResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The MaxCompute service and Tunnel endpoints for various network types in the region.
        self.data = data
        # The error code returned when the request fails.
        self.error_code = error_code
        # The error message returned when the request fails.
        self.error_msg = error_msg
        # The HTTP status code returned when the request fails.
        self.http_code = http_code
        # The ID of the request.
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
            temp_model = main_models.ListEndpointByRegionResponseBodyData()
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

class ListEndpointByRegionResponseBodyData(DaraModel):
    def __init__(
        self,
        classic: main_models.ListEndpointByRegionResponseBodyDataClassic = None,
        external: main_models.ListEndpointByRegionResponseBodyDataExternal = None,
        region: str = None,
        vpc: main_models.ListEndpointByRegionResponseBodyDataVpc = None,
    ):
        # The MaxCompute service and Tunnel endpoints for the Alibaba Cloud product interconnect network. The API retains the classic field name.
        self.classic = classic
        # The MaxCompute service and Tunnel endpoints for the Internet.
        self.external = external
        # The ID of the MaxCompute region to which these endpoints belong.
        self.region = region
        # The MaxCompute service and Tunnel endpoints for Virtual Private Cloud (VPC).
        self.vpc = vpc

    def validate(self):
        if self.classic:
            self.classic.validate()
        if self.external:
            self.external.validate()
        if self.vpc:
            self.vpc.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.classic is not None:
            result['classic'] = self.classic.to_map()

        if self.external is not None:
            result['external'] = self.external.to_map()

        if self.region is not None:
            result['region'] = self.region

        if self.vpc is not None:
            result['vpc'] = self.vpc.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('classic') is not None:
            temp_model = main_models.ListEndpointByRegionResponseBodyDataClassic()
            self.classic = temp_model.from_map(m.get('classic'))

        if m.get('external') is not None:
            temp_model = main_models.ListEndpointByRegionResponseBodyDataExternal()
            self.external = temp_model.from_map(m.get('external'))

        if m.get('region') is not None:
            self.region = m.get('region')

        if m.get('vpc') is not None:
            temp_model = main_models.ListEndpointByRegionResponseBodyDataVpc()
            self.vpc = temp_model.from_map(m.get('vpc'))

        return self

class ListEndpointByRegionResponseBodyDataVpc(DaraModel):
    def __init__(
        self,
        mc_endpoint: str = None,
        tunnel_endpoint: str = None,
    ):
        # The endpoint used to access the MaxCompute service over a VPC.
        self.mc_endpoint = mc_endpoint
        # The endpoint used for Tunnel data transfer over a VPC.
        self.tunnel_endpoint = tunnel_endpoint

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.mc_endpoint is not None:
            result['mcEndpoint'] = self.mc_endpoint

        if self.tunnel_endpoint is not None:
            result['tunnelEndpoint'] = self.tunnel_endpoint

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('mcEndpoint') is not None:
            self.mc_endpoint = m.get('mcEndpoint')

        if m.get('tunnelEndpoint') is not None:
            self.tunnel_endpoint = m.get('tunnelEndpoint')

        return self

class ListEndpointByRegionResponseBodyDataExternal(DaraModel):
    def __init__(
        self,
        mc_endpoint: str = None,
        tunnel_endpoint: str = None,
    ):
        # The endpoint for public network access to the MaxCompute service.
        self.mc_endpoint = mc_endpoint
        # The endpoint used for Tunnel data transfer over the Internet.
        self.tunnel_endpoint = tunnel_endpoint

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.mc_endpoint is not None:
            result['mcEndpoint'] = self.mc_endpoint

        if self.tunnel_endpoint is not None:
            result['tunnelEndpoint'] = self.tunnel_endpoint

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('mcEndpoint') is not None:
            self.mc_endpoint = m.get('mcEndpoint')

        if m.get('tunnelEndpoint') is not None:
            self.tunnel_endpoint = m.get('tunnelEndpoint')

        return self

class ListEndpointByRegionResponseBodyDataClassic(DaraModel):
    def __init__(
        self,
        mc_endpoint: str = None,
        tunnel_endpoint: str = None,
    ):
        # The endpoint used to access the MaxCompute service over the Alibaba Cloud product interconnect network.
        self.mc_endpoint = mc_endpoint
        # The endpoint used for Tunnel data transfer over the Alibaba Cloud product interconnect network.
        self.tunnel_endpoint = tunnel_endpoint

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.mc_endpoint is not None:
            result['mcEndpoint'] = self.mc_endpoint

        if self.tunnel_endpoint is not None:
            result['tunnelEndpoint'] = self.tunnel_endpoint

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('mcEndpoint') is not None:
            self.mc_endpoint = m.get('mcEndpoint')

        if m.get('tunnelEndpoint') is not None:
            self.tunnel_endpoint = m.get('tunnelEndpoint')

        return self

