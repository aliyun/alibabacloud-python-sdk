# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sasrasp20240727 import models as main_models
from darabonba.model import DaraModel

class DescribeSasInstancesResponseBody(DaraModel):
    def __init__(
        self,
        instances: List[main_models.DescribeSasInstancesResponseBodyInstances] = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The list of application protection instances.
        self.instances = instances
        # The request ID.
        self.request_id = request_id
        # The total number of instances that meet the query conditions.
        self.total_count = total_count

    def validate(self):
        if self.instances:
            for v1 in self.instances:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Instances'] = []
        if self.instances is not None:
            for k1 in self.instances:
                result['Instances'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.instances = []
        if m.get('Instances') is not None:
            for k1 in m.get('Instances'):
                temp_model = main_models.DescribeSasInstancesResponseBodyInstances()
                self.instances.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class DescribeSasInstancesResponseBodyInstances(DaraModel):
    def __init__(
        self,
        access_method: str = None,
        agent_version: str = None,
        application_id: str = None,
        application_name: str = None,
        circuit_switch: bool = None,
        host_id: str = None,
        hostname: str = None,
        ip: str = None,
        language: str = None,
        language_version: str = None,
        os_name: str = None,
        os_version: str = None,
        pid: str = None,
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
        # The application name.
        self.application_name = application_name
        # Specifies whether protection circuit breaking is triggered. Valid values:
        # - true: Circuit breaking is triggered.
        # - false: Circuit breaking is not triggered.
        self.circuit_switch = circuit_switch
        # The host ID.
        self.host_id = host_id
        # The hostname of the host where the instance resides.
        self.hostname = hostname
        # The IP address.
        self.ip = ip
        # The programming language used by the application. Valid values:
        # - java: Java.
        # - nodejs: Node.js.
        # - php: PHP.
        # - python: Python.
        self.language = language
        # The version of the programming language used by the application.
        self.language_version = language_version
        # The name of the operating system.
        self.os_name = os_name
        # The version of the operating system. This value is not returned currently.
        self.os_version = os_version
        # The process ID of the instance.
        self.pid = pid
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

        if self.application_name is not None:
            result['ApplicationName'] = self.application_name

        if self.circuit_switch is not None:
            result['CircuitSwitch'] = self.circuit_switch

        if self.host_id is not None:
            result['HostId'] = self.host_id

        if self.hostname is not None:
            result['Hostname'] = self.hostname

        if self.ip is not None:
            result['Ip'] = self.ip

        if self.language is not None:
            result['Language'] = self.language

        if self.language_version is not None:
            result['LanguageVersion'] = self.language_version

        if self.os_name is not None:
            result['OsName'] = self.os_name

        if self.os_version is not None:
            result['OsVersion'] = self.os_version

        if self.pid is not None:
            result['Pid'] = self.pid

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

        if m.get('ApplicationName') is not None:
            self.application_name = m.get('ApplicationName')

        if m.get('CircuitSwitch') is not None:
            self.circuit_switch = m.get('CircuitSwitch')

        if m.get('HostId') is not None:
            self.host_id = m.get('HostId')

        if m.get('Hostname') is not None:
            self.hostname = m.get('Hostname')

        if m.get('Ip') is not None:
            self.ip = m.get('Ip')

        if m.get('Language') is not None:
            self.language = m.get('Language')

        if m.get('LanguageVersion') is not None:
            self.language_version = m.get('LanguageVersion')

        if m.get('OsName') is not None:
            self.os_name = m.get('OsName')

        if m.get('OsVersion') is not None:
            self.os_version = m.get('OsVersion')

        if m.get('Pid') is not None:
            self.pid = m.get('Pid')

        if m.get('RaspType') is not None:
            self.rasp_type = m.get('RaspType')

        if m.get('SaleValidity') is not None:
            self.sale_validity = m.get('SaleValidity')

        if m.get('State') is not None:
            self.state = m.get('State')

        return self

