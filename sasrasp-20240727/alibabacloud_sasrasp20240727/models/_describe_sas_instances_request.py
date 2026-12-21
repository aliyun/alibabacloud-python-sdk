# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class DescribeSasInstancesRequest(DaraModel):
    def __init__(
        self,
        access_method: str = None,
        agent_version: str = None,
        application_id: str = None,
        circuit_switch: bool = None,
        host_id_list: List[str] = None,
        host_name: str = None,
        hostname: str = None,
        ip: str = None,
        page_number: int = None,
        page_size: int = None,
        rasp_type: str = None,
        sale_validity: int = None,
        state: str = None,
    ):
        # The access method of the instance. Valid values:
        # - ATTACH: Automatic access.
        # - MANUAL: Manual access.
        # - ACK: ACK access.
        # - SAE: SAE access.
        self.access_method = access_method
        # The version of the RASP agent.
        self.agent_version = agent_version
        # The application ID.
        self.application_id = application_id
        # Specifies whether to query only instances for which protection circuit breaking is triggered. If you set this parameter to true, only instances for which circuit breaking is triggered are returned. If you set this parameter to false or leave it empty, instances are not filtered by circuit breaking status.
        self.circuit_switch = circuit_switch
        # The list of host IDs.
        self.host_id_list = host_id_list
        # The hostname.
        self.host_name = host_name
        # A compatibility parameter that does not take effect. Use HostName instead.
        self.hostname = hostname
        # The IP address.
        self.ip = ip
        # The page number. Pages start from 1.
        # 
        # This parameter is required.
        self.page_number = page_number
        # The number of entries to return on each page. Valid values: 1 to 100.
        # 
        # This parameter is required.
        self.page_size = page_size
        # The programming language used by the application. Valid values:
        # - java: Java.
        # - nodejs: Node.js.
        # - php: PHP.
        # - python: Python.
        self.rasp_type = rasp_type
        # The authorization status of the instance. Valid values:
        # - 0: Authorized.
        # - 1: Unauthorized.
        self.sale_validity = sale_validity
        # The instance status. Valid values:
        # - online: Online.
        # - offline: Offline.
        self.state = state

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_method is not None:
            result['AccessMethod'] = self.access_method

        if self.agent_version is not None:
            result['AgentVersion'] = self.agent_version

        if self.application_id is not None:
            result['ApplicationId'] = self.application_id

        if self.circuit_switch is not None:
            result['CircuitSwitch'] = self.circuit_switch

        if self.host_id_list is not None:
            result['HostIdList'] = self.host_id_list

        if self.host_name is not None:
            result['HostName'] = self.host_name

        if self.hostname is not None:
            result['Hostname'] = self.hostname

        if self.ip is not None:
            result['Ip'] = self.ip

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.rasp_type is not None:
            result['RaspType'] = self.rasp_type

        if self.sale_validity is not None:
            result['SaleValidity'] = self.sale_validity

        if self.state is not None:
            result['State'] = self.state

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessMethod') is not None:
            self.access_method = m.get('AccessMethod')

        if m.get('AgentVersion') is not None:
            self.agent_version = m.get('AgentVersion')

        if m.get('ApplicationId') is not None:
            self.application_id = m.get('ApplicationId')

        if m.get('CircuitSwitch') is not None:
            self.circuit_switch = m.get('CircuitSwitch')

        if m.get('HostIdList') is not None:
            self.host_id_list = m.get('HostIdList')

        if m.get('HostName') is not None:
            self.host_name = m.get('HostName')

        if m.get('Hostname') is not None:
            self.hostname = m.get('Hostname')

        if m.get('Ip') is not None:
            self.ip = m.get('Ip')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RaspType') is not None:
            self.rasp_type = m.get('RaspType')

        if m.get('SaleValidity') is not None:
            self.sale_validity = m.get('SaleValidity')

        if m.get('State') is not None:
            self.state = m.get('State')

        return self

