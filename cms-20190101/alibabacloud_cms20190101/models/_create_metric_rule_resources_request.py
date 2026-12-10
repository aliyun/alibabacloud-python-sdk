# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateMetricRuleResourcesRequest(DaraModel):
    def __init__(
        self,
        overwrite: str = None,
        resources: str = None,
        rule_id: str = None,
    ):
        # Specifies whether to overwrite existing resources. Valid values:
        # 
        # - true: Overwrites existing resources. The resources submitted in this request overwrite the previously associated resources. This performs a full update.
        # 
        # - false: Does not overwrite existing resources. The resources submitted in this request do not overwrite the previously associated resources. The associated resources include both the previously associated resources and the newly submitted resources. This performs an incremental update.
        self.overwrite = overwrite
        # The associated resources. The value must be a JSON array.
        # > You can add up to 100 resource instances at a time. An alert rule can be associated with up to 3,000 instances.
        # >
        # 
        # This parameter is required.
        self.resources = resources
        # The ID of the alert rule.
        self.rule_id = rule_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.overwrite is not None:
            result['Overwrite'] = self.overwrite

        if self.resources is not None:
            result['Resources'] = self.resources

        if self.rule_id is not None:
            result['RuleId'] = self.rule_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Overwrite') is not None:
            self.overwrite = m.get('Overwrite')

        if m.get('Resources') is not None:
            self.resources = m.get('Resources')

        if m.get('RuleId') is not None:
            self.rule_id = m.get('RuleId')

        return self

