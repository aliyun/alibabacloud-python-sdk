# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_accessanalyzer20240201 import models as main_models
from darabonba.model import DaraModel

class ListFindingsResponseBody(DaraModel):
    def __init__(
        self,
        findings: List[main_models.ListFindingsResponseBodyFindings] = None,
        next_token: str = None,
        request_id: str = None,
    ):
        # The list of findings.
        self.findings = findings
        # The pagination token.
        self.next_token = next_token
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.findings:
            for v1 in self.findings:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Findings'] = []
        if self.findings is not None:
            for k1 in self.findings:
                result['Findings'].append(k1.to_map() if k1 else None)

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.findings = []
        if m.get('Findings') is not None:
            for k1 in m.get('Findings'):
                temp_model = main_models.ListFindingsResponseBodyFindings()
                self.findings.append(temp_model.from_map(k1))

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListFindingsResponseBodyFindings(DaraModel):
    def __init__(
        self,
        analyzed_time: str = None,
        created_time: str = None,
        error: str = None,
        finding_type: str = None,
        id: str = None,
        resource_arn: str = None,
        resource_owner_account: str = None,
        resource_type: str = None,
        status: str = None,
        updated_time: str = None,
    ):
        # The time when the resource was last analyzed. The time is in ISO 8601 format in UTC.
        self.analyzed_time = analyzed_time
        # The time when the finding was created. The time is in ISO 8601 format in UTC.
        self.created_time = created_time
        # The error message during analysis. This value is empty if no error occurred.
        self.error = error
        # The type of the finding.
        self.finding_type = finding_type
        # The unique identifier of the finding.
        self.id = id
        # The Alibaba Cloud Resource Name (ARN) of the analyzed resource.
        self.resource_arn = resource_arn
        # The account ID that owns the analyzed resource.
        self.resource_owner_account = resource_owner_account
        # The type of the analyzed resource.
        self.resource_type = resource_type
        # The status of the finding. Valid values:
        # - Active: Active.
        # - Resolved: Resolved.
        # - Archived: Archived.
        self.status = status
        # The time when the finding was last updated. The time is in ISO 8601 format in UTC.
        self.updated_time = updated_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.analyzed_time is not None:
            result['AnalyzedTime'] = self.analyzed_time

        if self.created_time is not None:
            result['CreatedTime'] = self.created_time

        if self.error is not None:
            result['Error'] = self.error

        if self.finding_type is not None:
            result['FindingType'] = self.finding_type

        if self.id is not None:
            result['Id'] = self.id

        if self.resource_arn is not None:
            result['ResourceArn'] = self.resource_arn

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_type is not None:
            result['ResourceType'] = self.resource_type

        if self.status is not None:
            result['Status'] = self.status

        if self.updated_time is not None:
            result['UpdatedTime'] = self.updated_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AnalyzedTime') is not None:
            self.analyzed_time = m.get('AnalyzedTime')

        if m.get('CreatedTime') is not None:
            self.created_time = m.get('CreatedTime')

        if m.get('Error') is not None:
            self.error = m.get('Error')

        if m.get('FindingType') is not None:
            self.finding_type = m.get('FindingType')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('ResourceArn') is not None:
            self.resource_arn = m.get('ResourceArn')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceType') is not None:
            self.resource_type = m.get('ResourceType')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('UpdatedTime') is not None:
            self.updated_time = m.get('UpdatedTime')

        return self

