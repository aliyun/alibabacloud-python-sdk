# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_hdr20170925 import models as main_models
from darabonba.model import DaraModel

class DescribeSummaryResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        db_server_count: int = None,
        message: str = None,
        replication_details: main_models.DescribeSummaryResponseBodyReplicationDetails = None,
        request_id: str = None,
        server_count: int = None,
        site_count: int = None,
        success: bool = None,
        total_size: int = None,
    ):
        # The status code.
        self.code = code
        # The number of database servers.
        self.db_server_count = db_server_count
        # The returned message.
        self.message = message
        # The replication status statistics information.
        self.replication_details = replication_details
        # The request ID.
        self.request_id = request_id
        # The total number of protected servers.
        self.server_count = server_count
        # The number of sites.
        self.site_count = site_count
        # Indicates whether the request is successful.
        self.success = success
        # The total number of site pairs.
        self.total_size = total_size

    def validate(self):
        if self.replication_details:
            self.replication_details.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.db_server_count is not None:
            result['DbServerCount'] = self.db_server_count

        if self.message is not None:
            result['Message'] = self.message

        if self.replication_details is not None:
            result['ReplicationDetails'] = self.replication_details.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.server_count is not None:
            result['ServerCount'] = self.server_count

        if self.site_count is not None:
            result['SiteCount'] = self.site_count

        if self.success is not None:
            result['Success'] = self.success

        if self.total_size is not None:
            result['TotalSize'] = self.total_size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('DbServerCount') is not None:
            self.db_server_count = m.get('DbServerCount')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('ReplicationDetails') is not None:
            temp_model = main_models.DescribeSummaryResponseBodyReplicationDetails()
            self.replication_details = temp_model.from_map(m.get('ReplicationDetails'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('ServerCount') is not None:
            self.server_count = m.get('ServerCount')

        if m.get('SiteCount') is not None:
            self.site_count = m.get('SiteCount')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('TotalSize') is not None:
            self.total_size = m.get('TotalSize')

        return self

class DescribeSummaryResponseBodyReplicationDetails(DaraModel):
    def __init__(
        self,
        critical_servers: main_models.DescribeSummaryResponseBodyReplicationDetailsCriticalServers = None,
        not_applicable_servers: main_models.DescribeSummaryResponseBodyReplicationDetailsNotApplicableServers = None,
        warning_servers: main_models.DescribeSummaryResponseBodyReplicationDetailsWarningServers = None,
    ):
        self.critical_servers = critical_servers
        self.not_applicable_servers = not_applicable_servers
        self.warning_servers = warning_servers

    def validate(self):
        if self.critical_servers:
            self.critical_servers.validate()
        if self.not_applicable_servers:
            self.not_applicable_servers.validate()
        if self.warning_servers:
            self.warning_servers.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.critical_servers is not None:
            result['CriticalServers'] = self.critical_servers.to_map()

        if self.not_applicable_servers is not None:
            result['NotApplicableServers'] = self.not_applicable_servers.to_map()

        if self.warning_servers is not None:
            result['WarningServers'] = self.warning_servers.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CriticalServers') is not None:
            temp_model = main_models.DescribeSummaryResponseBodyReplicationDetailsCriticalServers()
            self.critical_servers = temp_model.from_map(m.get('CriticalServers'))

        if m.get('NotApplicableServers') is not None:
            temp_model = main_models.DescribeSummaryResponseBodyReplicationDetailsNotApplicableServers()
            self.not_applicable_servers = temp_model.from_map(m.get('NotApplicableServers'))

        if m.get('WarningServers') is not None:
            temp_model = main_models.DescribeSummaryResponseBodyReplicationDetailsWarningServers()
            self.warning_servers = temp_model.from_map(m.get('WarningServers'))

        return self

class DescribeSummaryResponseBodyReplicationDetailsWarningServers(DaraModel):
    def __init__(
        self,
        warning_server: List[main_models.DescribeSummaryResponseBodyReplicationDetailsWarningServersWarningServer] = None,
    ):
        self.warning_server = warning_server

    def validate(self):
        if self.warning_server:
            for v1 in self.warning_server:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['warningServer'] = []
        if self.warning_server is not None:
            for k1 in self.warning_server:
                result['warningServer'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.warning_server = []
        if m.get('warningServer') is not None:
            for k1 in m.get('warningServer'):
                temp_model = main_models.DescribeSummaryResponseBodyReplicationDetailsWarningServersWarningServer()
                self.warning_server.append(temp_model.from_map(k1))

        return self

class DescribeSummaryResponseBodyReplicationDetailsWarningServersWarningServer(DaraModel):
    def __init__(
        self,
        connection_status: str = None,
        instance_id: str = None,
        rpo: int = None,
        server_id: str = None,
        site_pair_id: str = None,
        status: str = None,
    ):
        self.connection_status = connection_status
        self.instance_id = instance_id
        self.rpo = rpo
        self.server_id = server_id
        self.site_pair_id = site_pair_id
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.connection_status is not None:
            result['ConnectionStatus'] = self.connection_status

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.rpo is not None:
            result['Rpo'] = self.rpo

        if self.server_id is not None:
            result['ServerId'] = self.server_id

        if self.site_pair_id is not None:
            result['SitePairId'] = self.site_pair_id

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConnectionStatus') is not None:
            self.connection_status = m.get('ConnectionStatus')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('Rpo') is not None:
            self.rpo = m.get('Rpo')

        if m.get('ServerId') is not None:
            self.server_id = m.get('ServerId')

        if m.get('SitePairId') is not None:
            self.site_pair_id = m.get('SitePairId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

class DescribeSummaryResponseBodyReplicationDetailsNotApplicableServers(DaraModel):
    def __init__(
        self,
        not_applicable_server: List[main_models.DescribeSummaryResponseBodyReplicationDetailsNotApplicableServersNotApplicableServer] = None,
    ):
        self.not_applicable_server = not_applicable_server

    def validate(self):
        if self.not_applicable_server:
            for v1 in self.not_applicable_server:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['notApplicableServer'] = []
        if self.not_applicable_server is not None:
            for k1 in self.not_applicable_server:
                result['notApplicableServer'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.not_applicable_server = []
        if m.get('notApplicableServer') is not None:
            for k1 in m.get('notApplicableServer'):
                temp_model = main_models.DescribeSummaryResponseBodyReplicationDetailsNotApplicableServersNotApplicableServer()
                self.not_applicable_server.append(temp_model.from_map(k1))

        return self

class DescribeSummaryResponseBodyReplicationDetailsNotApplicableServersNotApplicableServer(DaraModel):
    def __init__(
        self,
        connection_status: str = None,
        instance_id: str = None,
        rpo: int = None,
        server_id: str = None,
        site_pair_id: str = None,
        status: str = None,
    ):
        self.connection_status = connection_status
        self.instance_id = instance_id
        self.rpo = rpo
        self.server_id = server_id
        self.site_pair_id = site_pair_id
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.connection_status is not None:
            result['ConnectionStatus'] = self.connection_status

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.rpo is not None:
            result['Rpo'] = self.rpo

        if self.server_id is not None:
            result['ServerId'] = self.server_id

        if self.site_pair_id is not None:
            result['SitePairId'] = self.site_pair_id

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConnectionStatus') is not None:
            self.connection_status = m.get('ConnectionStatus')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('Rpo') is not None:
            self.rpo = m.get('Rpo')

        if m.get('ServerId') is not None:
            self.server_id = m.get('ServerId')

        if m.get('SitePairId') is not None:
            self.site_pair_id = m.get('SitePairId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

class DescribeSummaryResponseBodyReplicationDetailsCriticalServers(DaraModel):
    def __init__(
        self,
        critical_server: List[main_models.DescribeSummaryResponseBodyReplicationDetailsCriticalServersCriticalServer] = None,
    ):
        self.critical_server = critical_server

    def validate(self):
        if self.critical_server:
            for v1 in self.critical_server:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['criticalServer'] = []
        if self.critical_server is not None:
            for k1 in self.critical_server:
                result['criticalServer'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.critical_server = []
        if m.get('criticalServer') is not None:
            for k1 in m.get('criticalServer'):
                temp_model = main_models.DescribeSummaryResponseBodyReplicationDetailsCriticalServersCriticalServer()
                self.critical_server.append(temp_model.from_map(k1))

        return self

class DescribeSummaryResponseBodyReplicationDetailsCriticalServersCriticalServer(DaraModel):
    def __init__(
        self,
        connection_status: str = None,
        instance_id: str = None,
        rpo: int = None,
        server_id: str = None,
        site_pair_id: str = None,
        status: str = None,
    ):
        self.connection_status = connection_status
        self.instance_id = instance_id
        self.rpo = rpo
        self.server_id = server_id
        self.site_pair_id = site_pair_id
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.connection_status is not None:
            result['ConnectionStatus'] = self.connection_status

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.rpo is not None:
            result['Rpo'] = self.rpo

        if self.server_id is not None:
            result['ServerId'] = self.server_id

        if self.site_pair_id is not None:
            result['SitePairId'] = self.site_pair_id

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConnectionStatus') is not None:
            self.connection_status = m.get('ConnectionStatus')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('Rpo') is not None:
            self.rpo = m.get('Rpo')

        if m.get('ServerId') is not None:
            self.server_id = m.get('ServerId')

        if m.get('SitePairId') is not None:
            self.site_pair_id = m.get('SitePairId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

