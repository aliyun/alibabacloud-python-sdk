# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_hdr20170925 import models as main_models
from darabonba.model import DaraModel

class DescribeSitePairStatisticsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
        primary_site_gateway_info: main_models.DescribeSitePairStatisticsResponseBodyPrimarySiteGatewayInfo = None,
        primary_site_servers: main_models.DescribeSitePairStatisticsResponseBodyPrimarySiteServers = None,
        request_id: str = None,
        secondary_site_gateway_info: main_models.DescribeSitePairStatisticsResponseBodySecondarySiteGatewayInfo = None,
        secondary_site_servers: main_models.DescribeSitePairStatisticsResponseBodySecondarySiteServers = None,
        success: bool = None,
    ):
        # Status code.
        self.code = code
        # Response message.
        self.message = message
        # Information about the primary site gateway.
        self.primary_site_gateway_info = primary_site_gateway_info
        self.primary_site_servers = primary_site_servers
        # Request ID.
        self.request_id = request_id
        # Information about the secondary site gateway.
        self.secondary_site_gateway_info = secondary_site_gateway_info
        self.secondary_site_servers = secondary_site_servers
        # Indicates whether the request succeeded.
        self.success = success

    def validate(self):
        if self.primary_site_gateway_info:
            self.primary_site_gateway_info.validate()
        if self.primary_site_servers:
            self.primary_site_servers.validate()
        if self.secondary_site_gateway_info:
            self.secondary_site_gateway_info.validate()
        if self.secondary_site_servers:
            self.secondary_site_servers.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.message is not None:
            result['Message'] = self.message

        if self.primary_site_gateway_info is not None:
            result['PrimarySiteGatewayInfo'] = self.primary_site_gateway_info.to_map()

        if self.primary_site_servers is not None:
            result['PrimarySiteServers'] = self.primary_site_servers.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.secondary_site_gateway_info is not None:
            result['SecondarySiteGatewayInfo'] = self.secondary_site_gateway_info.to_map()

        if self.secondary_site_servers is not None:
            result['SecondarySiteServers'] = self.secondary_site_servers.to_map()

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('PrimarySiteGatewayInfo') is not None:
            temp_model = main_models.DescribeSitePairStatisticsResponseBodyPrimarySiteGatewayInfo()
            self.primary_site_gateway_info = temp_model.from_map(m.get('PrimarySiteGatewayInfo'))

        if m.get('PrimarySiteServers') is not None:
            temp_model = main_models.DescribeSitePairStatisticsResponseBodyPrimarySiteServers()
            self.primary_site_servers = temp_model.from_map(m.get('PrimarySiteServers'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('SecondarySiteGatewayInfo') is not None:
            temp_model = main_models.DescribeSitePairStatisticsResponseBodySecondarySiteGatewayInfo()
            self.secondary_site_gateway_info = temp_model.from_map(m.get('SecondarySiteGatewayInfo'))

        if m.get('SecondarySiteServers') is not None:
            temp_model = main_models.DescribeSitePairStatisticsResponseBodySecondarySiteServers()
            self.secondary_site_servers = temp_model.from_map(m.get('SecondarySiteServers'))

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class DescribeSitePairStatisticsResponseBodySecondarySiteServers(DaraModel):
    def __init__(
        self,
        server: List[main_models.DescribeSitePairStatisticsResponseBodySecondarySiteServersServer] = None,
    ):
        self.server = server

    def validate(self):
        if self.server:
            for v1 in self.server:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['server'] = []
        if self.server is not None:
            for k1 in self.server:
                result['server'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.server = []
        if m.get('server') is not None:
            for k1 in m.get('server'):
                temp_model = main_models.DescribeSitePairStatisticsResponseBodySecondarySiteServersServer()
                self.server.append(temp_model.from_map(k1))

        return self

class DescribeSitePairStatisticsResponseBodySecondarySiteServersServer(DaraModel):
    def __init__(
        self,
        agent_version: str = None,
        connection_status: str = None,
        ip_address: str = None,
        server_id: str = None,
    ):
        self.agent_version = agent_version
        self.connection_status = connection_status
        self.ip_address = ip_address
        self.server_id = server_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_version is not None:
            result['AgentVersion'] = self.agent_version

        if self.connection_status is not None:
            result['ConnectionStatus'] = self.connection_status

        if self.ip_address is not None:
            result['IpAddress'] = self.ip_address

        if self.server_id is not None:
            result['ServerId'] = self.server_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AgentVersion') is not None:
            self.agent_version = m.get('AgentVersion')

        if m.get('ConnectionStatus') is not None:
            self.connection_status = m.get('ConnectionStatus')

        if m.get('IpAddress') is not None:
            self.ip_address = m.get('IpAddress')

        if m.get('ServerId') is not None:
            self.server_id = m.get('ServerId')

        return self

class DescribeSitePairStatisticsResponseBodySecondarySiteGatewayInfo(DaraModel):
    def __init__(
        self,
        gateway_id: str = None,
        heartbeated_time: int = None,
        status: str = None,
        version: str = None,
    ):
        # Gateway ID.
        self.gateway_id = gateway_id
        # Timestamp of the last gateway heartbeat.
        self.heartbeated_time = heartbeated_time
        # Gateway status.
        self.status = status
        # Gateway version.
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.heartbeated_time is not None:
            result['HeartbeatedTime'] = self.heartbeated_time

        if self.status is not None:
            result['Status'] = self.status

        if self.version is not None:
            result['Version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('HeartbeatedTime') is not None:
            self.heartbeated_time = m.get('HeartbeatedTime')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Version') is not None:
            self.version = m.get('Version')

        return self

class DescribeSitePairStatisticsResponseBodyPrimarySiteServers(DaraModel):
    def __init__(
        self,
        server: List[main_models.DescribeSitePairStatisticsResponseBodyPrimarySiteServersServer] = None,
    ):
        self.server = server

    def validate(self):
        if self.server:
            for v1 in self.server:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['server'] = []
        if self.server is not None:
            for k1 in self.server:
                result['server'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.server = []
        if m.get('server') is not None:
            for k1 in m.get('server'):
                temp_model = main_models.DescribeSitePairStatisticsResponseBodyPrimarySiteServersServer()
                self.server.append(temp_model.from_map(k1))

        return self

class DescribeSitePairStatisticsResponseBodyPrimarySiteServersServer(DaraModel):
    def __init__(
        self,
        agent_version: str = None,
        connection_status: str = None,
        ip_address: str = None,
        server_id: str = None,
    ):
        self.agent_version = agent_version
        self.connection_status = connection_status
        self.ip_address = ip_address
        self.server_id = server_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_version is not None:
            result['AgentVersion'] = self.agent_version

        if self.connection_status is not None:
            result['ConnectionStatus'] = self.connection_status

        if self.ip_address is not None:
            result['IpAddress'] = self.ip_address

        if self.server_id is not None:
            result['ServerId'] = self.server_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AgentVersion') is not None:
            self.agent_version = m.get('AgentVersion')

        if m.get('ConnectionStatus') is not None:
            self.connection_status = m.get('ConnectionStatus')

        if m.get('IpAddress') is not None:
            self.ip_address = m.get('IpAddress')

        if m.get('ServerId') is not None:
            self.server_id = m.get('ServerId')

        return self

class DescribeSitePairStatisticsResponseBodyPrimarySiteGatewayInfo(DaraModel):
    def __init__(
        self,
        gateway_id: str = None,
        heartbeated_time: int = None,
        status: str = None,
        version: str = None,
    ):
        # Gateway ID.
        self.gateway_id = gateway_id
        # Timestamp of the last gateway heartbeat.
        self.heartbeated_time = heartbeated_time
        # Gateway status.
        self.status = status
        # Gateway version.
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.heartbeated_time is not None:
            result['HeartbeatedTime'] = self.heartbeated_time

        if self.status is not None:
            result['Status'] = self.status

        if self.version is not None:
            result['Version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('HeartbeatedTime') is not None:
            self.heartbeated_time = m.get('HeartbeatedTime')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Version') is not None:
            self.version = m.get('Version')

        return self

