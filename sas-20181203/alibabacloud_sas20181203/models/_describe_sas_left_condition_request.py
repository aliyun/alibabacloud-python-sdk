# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeSasLeftConditionRequest(DaraModel):
    def __init__(
        self,
        condition_type: str = None,
        filter_conditions: str = None,
        lang: str = None,
        source_ip: str = None,
    ):
        # This parameter is required.
        self.condition_type = condition_type
        self.filter_conditions = filter_conditions
        self.lang = lang
        self.source_ip = source_ip

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.condition_type is not None:
            result['ConditionType'] = self.condition_type

        if self.filter_conditions is not None:
            result['FilterConditions'] = self.filter_conditions

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.source_ip is not None:
            result['SourceIp'] = self.source_ip

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConditionType') is not None:
            self.condition_type = m.get('ConditionType')

        if m.get('FilterConditions') is not None:
            self.filter_conditions = m.get('FilterConditions')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('SourceIp') is not None:
            self.source_ip = m.get('SourceIp')

        return self

