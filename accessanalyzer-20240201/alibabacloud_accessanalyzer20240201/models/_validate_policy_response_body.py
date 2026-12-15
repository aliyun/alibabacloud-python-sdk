# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_accessanalyzer20240201 import models as main_models
from darabonba.model import DaraModel

class ValidatePolicyResponseBody(DaraModel):
    def __init__(
        self,
        findings: List[main_models.ValidatePolicyResponseBodyFindings] = None,
        next_token: str = None,
        request_id: str = None,
    ):
        # The list of issues found during policy validation.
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
                temp_model = main_models.ValidatePolicyResponseBodyFindings()
                self.findings.append(temp_model.from_map(k1))

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ValidatePolicyResponseBodyFindings(DaraModel):
    def __init__(
        self,
        finding_type: str = None,
        issue_code: str = None,
        paths: List[str] = None,
    ):
        # The type of the analysis result.
        self.finding_type = finding_type
        # The unique code of the issue that identifies the specific validation rule.
        self.issue_code = issue_code
        # The list of path locations of the issue in the policy document.
        self.paths = paths

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.finding_type is not None:
            result['FindingType'] = self.finding_type

        if self.issue_code is not None:
            result['IssueCode'] = self.issue_code

        if self.paths is not None:
            result['Paths'] = self.paths

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FindingType') is not None:
            self.finding_type = m.get('FindingType')

        if m.get('IssueCode') is not None:
            self.issue_code = m.get('IssueCode')

        if m.get('Paths') is not None:
            self.paths = m.get('Paths')

        return self

