# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class UpdateFindingsRequest(DaraModel):
    def __init__(
        self,
        analyzer_name: str = None,
        finding_ids: List[str] = None,
        resource_arn: str = None,
        status: str = None,
    ):
        # The analyzer name.
        # 
        # This parameter is required.
        self.analyzer_name = analyzer_name
        # The list of finding IDs to update.
        self.finding_ids = finding_ids
        # Updates the status of all findings under the specified resource by resource ARN.
        self.resource_arn = resource_arn
        # The target status to update to.
        # 
        # This parameter is required.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.analyzer_name is not None:
            result['AnalyzerName'] = self.analyzer_name

        if self.finding_ids is not None:
            result['FindingIds'] = self.finding_ids

        if self.resource_arn is not None:
            result['ResourceArn'] = self.resource_arn

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AnalyzerName') is not None:
            self.analyzer_name = m.get('AnalyzerName')

        if m.get('FindingIds') is not None:
            self.finding_ids = m.get('FindingIds')

        if m.get('ResourceArn') is not None:
            self.resource_arn = m.get('ResourceArn')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

