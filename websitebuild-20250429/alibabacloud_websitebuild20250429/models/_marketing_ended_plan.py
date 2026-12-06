# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class MarketingEndedPlan(DaraModel):
    def __init__(
        self,
        end_date: str = None,
        plan_id: str = None,
        project_id: str = None,
    ):
        # The end date of the plan, in yyyy-MM-dd format.
        self.end_date = end_date
        # The creation plan ID.
        self.plan_id = plan_id
        # The GEO project ID.
        self.project_id = project_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_date is not None:
            result['EndDate'] = self.end_date

        if self.plan_id is not None:
            result['PlanId'] = self.plan_id

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndDate') is not None:
            self.end_date = m.get('EndDate')

        if m.get('PlanId') is not None:
            self.plan_id = m.get('PlanId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

