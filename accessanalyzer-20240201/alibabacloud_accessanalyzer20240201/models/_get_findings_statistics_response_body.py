# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_accessanalyzer20240201 import models as main_models
from darabonba.model import DaraModel

class GetFindingsStatisticsResponseBody(DaraModel):
    def __init__(
        self,
        findings_statistics: main_models.GetFindingsStatisticsResponseBodyFindingsStatistics = None,
        last_updated_time: str = None,
        request_id: str = None,
    ):
        # The statistics details of the findings.
        self.findings_statistics = findings_statistics
        # The last update time of the statistics. The time is in ISO 8601 format and in the UTC time zone.
        self.last_updated_time = last_updated_time
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.findings_statistics:
            self.findings_statistics.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.findings_statistics is not None:
            result['FindingsStatistics'] = self.findings_statistics.to_map()

        if self.last_updated_time is not None:
            result['LastUpdatedTime'] = self.last_updated_time

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FindingsStatistics') is not None:
            temp_model = main_models.GetFindingsStatisticsResponseBodyFindingsStatistics()
            self.findings_statistics = temp_model.from_map(m.get('FindingsStatistics'))

        if m.get('LastUpdatedTime') is not None:
            self.last_updated_time = m.get('LastUpdatedTime')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetFindingsStatisticsResponseBodyFindingsStatistics(DaraModel):
    def __init__(
        self,
        external_access_findings_statistics: main_models.GetFindingsStatisticsResponseBodyFindingsStatisticsExternalAccessFindingsStatistics = None,
        over_privileged_findings_statistics: main_models.GetFindingsStatisticsResponseBodyFindingsStatisticsOverPrivilegedFindingsStatistics = None,
    ):
        # The statistics information of analysis results for the ExternalAccess analyzer.
        self.external_access_findings_statistics = external_access_findings_statistics
        # The statistics information of analysis results for the OverPrivileged analyzer.
        self.over_privileged_findings_statistics = over_privileged_findings_statistics

    def validate(self):
        if self.external_access_findings_statistics:
            self.external_access_findings_statistics.validate()
        if self.over_privileged_findings_statistics:
            self.over_privileged_findings_statistics.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.external_access_findings_statistics is not None:
            result['ExternalAccessFindingsStatistics'] = self.external_access_findings_statistics.to_map()

        if self.over_privileged_findings_statistics is not None:
            result['OverPrivilegedFindingsStatistics'] = self.over_privileged_findings_statistics.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ExternalAccessFindingsStatistics') is not None:
            temp_model = main_models.GetFindingsStatisticsResponseBodyFindingsStatisticsExternalAccessFindingsStatistics()
            self.external_access_findings_statistics = temp_model.from_map(m.get('ExternalAccessFindingsStatistics'))

        if m.get('OverPrivilegedFindingsStatistics') is not None:
            temp_model = main_models.GetFindingsStatisticsResponseBodyFindingsStatisticsOverPrivilegedFindingsStatistics()
            self.over_privileged_findings_statistics = temp_model.from_map(m.get('OverPrivilegedFindingsStatistics'))

        return self

class GetFindingsStatisticsResponseBodyFindingsStatisticsOverPrivilegedFindingsStatistics(DaraModel):
    def __init__(
        self,
        over_privileged_type_statistics: List[main_models.GetFindingsStatisticsResponseBodyFindingsStatisticsOverPrivilegedFindingsStatisticsOverPrivilegedTypeStatistics] = None,
        top_accounts: List[main_models.GetFindingsStatisticsResponseBodyFindingsStatisticsOverPrivilegedFindingsStatisticsTopAccounts] = None,
        total_active_findings: int = None,
        total_archived_findings: int = None,
        total_resolved_findings: int = None,
    ):
        # The list of over-privileged finding types and their counts.
        self.over_privileged_type_statistics = over_privileged_type_statistics
        # The information about the top 10 Alibaba Cloud accounts with the most active findings. This parameter is returned only when the scope is set to RD. If the scope is set to Account, an empty value is returned.
        self.top_accounts = top_accounts
        # The total number of active findings.
        self.total_active_findings = total_active_findings
        # The total number of archived findings.
        self.total_archived_findings = total_archived_findings
        # The total number of resolved findings.
        self.total_resolved_findings = total_resolved_findings

    def validate(self):
        if self.over_privileged_type_statistics:
            for v1 in self.over_privileged_type_statistics:
                 if v1:
                    v1.validate()
        if self.top_accounts:
            for v1 in self.top_accounts:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['OverPrivilegedTypeStatistics'] = []
        if self.over_privileged_type_statistics is not None:
            for k1 in self.over_privileged_type_statistics:
                result['OverPrivilegedTypeStatistics'].append(k1.to_map() if k1 else None)

        result['TopAccounts'] = []
        if self.top_accounts is not None:
            for k1 in self.top_accounts:
                result['TopAccounts'].append(k1.to_map() if k1 else None)

        if self.total_active_findings is not None:
            result['TotalActiveFindings'] = self.total_active_findings

        if self.total_archived_findings is not None:
            result['TotalArchivedFindings'] = self.total_archived_findings

        if self.total_resolved_findings is not None:
            result['TotalResolvedFindings'] = self.total_resolved_findings

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.over_privileged_type_statistics = []
        if m.get('OverPrivilegedTypeStatistics') is not None:
            for k1 in m.get('OverPrivilegedTypeStatistics'):
                temp_model = main_models.GetFindingsStatisticsResponseBodyFindingsStatisticsOverPrivilegedFindingsStatisticsOverPrivilegedTypeStatistics()
                self.over_privileged_type_statistics.append(temp_model.from_map(k1))

        self.top_accounts = []
        if m.get('TopAccounts') is not None:
            for k1 in m.get('TopAccounts'):
                temp_model = main_models.GetFindingsStatisticsResponseBodyFindingsStatisticsOverPrivilegedFindingsStatisticsTopAccounts()
                self.top_accounts.append(temp_model.from_map(k1))

        if m.get('TotalActiveFindings') is not None:
            self.total_active_findings = m.get('TotalActiveFindings')

        if m.get('TotalArchivedFindings') is not None:
            self.total_archived_findings = m.get('TotalArchivedFindings')

        if m.get('TotalResolvedFindings') is not None:
            self.total_resolved_findings = m.get('TotalResolvedFindings')

        return self

class GetFindingsStatisticsResponseBodyFindingsStatisticsOverPrivilegedFindingsStatisticsTopAccounts(DaraModel):
    def __init__(
        self,
        account_id: str = None,
        active_findings_count: int = None,
        details: Dict[str, int] = None,
    ):
        # The ID of the Alibaba Cloud account.
        self.account_id = account_id
        # The number of active findings for the account.
        self.active_findings_count = active_findings_count
        # The number of active findings for each finding type.
        self.details = details

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.account_id is not None:
            result['AccountId'] = self.account_id

        if self.active_findings_count is not None:
            result['ActiveFindingsCount'] = self.active_findings_count

        if self.details is not None:
            result['Details'] = self.details

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccountId') is not None:
            self.account_id = m.get('AccountId')

        if m.get('ActiveFindingsCount') is not None:
            self.active_findings_count = m.get('ActiveFindingsCount')

        if m.get('Details') is not None:
            self.details = m.get('Details')

        return self

class GetFindingsStatisticsResponseBodyFindingsStatisticsOverPrivilegedFindingsStatisticsOverPrivilegedTypeStatistics(DaraModel):
    def __init__(
        self,
        active_findings_count: int = None,
        over_privileged_type: str = None,
    ):
        # The number of active findings for the type.
        self.active_findings_count = active_findings_count
        # The over-privileged finding type.
        self.over_privileged_type = over_privileged_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.active_findings_count is not None:
            result['ActiveFindingsCount'] = self.active_findings_count

        if self.over_privileged_type is not None:
            result['OverPrivilegedType'] = self.over_privileged_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ActiveFindingsCount') is not None:
            self.active_findings_count = m.get('ActiveFindingsCount')

        if m.get('OverPrivilegedType') is not None:
            self.over_privileged_type = m.get('OverPrivilegedType')

        return self

class GetFindingsStatisticsResponseBodyFindingsStatisticsExternalAccessFindingsStatistics(DaraModel):
    def __init__(
        self,
        resource_type_statistics: Dict[str, main_models.FindingsStatisticsExternalAccessFindingsStatisticsResourceTypeStatisticsValue] = None,
        total_active_findings: int = None,
        total_archived_findings: int = None,
        total_resolved_findings: int = None,
    ):
        # The statistics information of analysis results for each resource type.
        self.resource_type_statistics = resource_type_statistics
        # The total number of active findings.
        self.total_active_findings = total_active_findings
        # The total number of archived findings.
        self.total_archived_findings = total_archived_findings
        # The total number of resolved findings.
        self.total_resolved_findings = total_resolved_findings

    def validate(self):
        if self.resource_type_statistics:
            for v1 in self.resource_type_statistics.values():
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ResourceTypeStatistics'] = {}
        if self.resource_type_statistics is not None:
            for k1, v1 in self.resource_type_statistics.items():
                result['ResourceTypeStatistics'][k1] = v1.to_map() if v1 else None

        if self.total_active_findings is not None:
            result['TotalActiveFindings'] = self.total_active_findings

        if self.total_archived_findings is not None:
            result['TotalArchivedFindings'] = self.total_archived_findings

        if self.total_resolved_findings is not None:
            result['TotalResolvedFindings'] = self.total_resolved_findings

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.resource_type_statistics = {}
        if m.get('ResourceTypeStatistics') is not None:
            for k1, v1 in m.get('ResourceTypeStatistics').items():
                temp_model = main_models.FindingsStatisticsExternalAccessFindingsStatisticsResourceTypeStatisticsValue()
                self.resource_type_statistics[k1] = temp_model.from_map(v1)

        if m.get('TotalActiveFindings') is not None:
            self.total_active_findings = m.get('TotalActiveFindings')

        if m.get('TotalArchivedFindings') is not None:
            self.total_archived_findings = m.get('TotalArchivedFindings')

        if m.get('TotalResolvedFindings') is not None:
            self.total_resolved_findings = m.get('TotalResolvedFindings')

        return self

