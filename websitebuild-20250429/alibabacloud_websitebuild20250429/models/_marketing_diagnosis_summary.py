# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class MarketingDiagnosisSummary(DaraModel):
    def __init__(
        self,
        brand_mention_rate: float = None,
        brand_name: str = None,
        completed_at: int = None,
        diagnosis_id: str = None,
        target_url: str = None,
        task_id: str = None,
    ):
        self.brand_mention_rate = brand_mention_rate
        self.brand_name = brand_name
        self.completed_at = completed_at
        self.diagnosis_id = diagnosis_id
        self.target_url = target_url
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.brand_mention_rate is not None:
            result['BrandMentionRate'] = self.brand_mention_rate

        if self.brand_name is not None:
            result['BrandName'] = self.brand_name

        if self.completed_at is not None:
            result['CompletedAt'] = self.completed_at

        if self.diagnosis_id is not None:
            result['DiagnosisId'] = self.diagnosis_id

        if self.target_url is not None:
            result['TargetUrl'] = self.target_url

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BrandMentionRate') is not None:
            self.brand_mention_rate = m.get('BrandMentionRate')

        if m.get('BrandName') is not None:
            self.brand_name = m.get('BrandName')

        if m.get('CompletedAt') is not None:
            self.completed_at = m.get('CompletedAt')

        if m.get('DiagnosisId') is not None:
            self.diagnosis_id = m.get('DiagnosisId')

        if m.get('TargetUrl') is not None:
            self.target_url = m.get('TargetUrl')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        return self

