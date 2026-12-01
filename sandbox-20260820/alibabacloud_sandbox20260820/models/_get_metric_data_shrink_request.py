# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetMetricDataShrinkRequest(DaraModel):
    def __init__(
        self,
        end_time: str = None,
        group_by_shrink: str = None,
        metric_names_shrink: str = None,
        period: int = None,
        sandbox_id: str = None,
        sandbox_plan: str = None,
        start_time: str = None,
        team_id: str = None,
        template_id: str = None,
        time: str = None,
    ):
        # The end time for a time-series query, exclusive. Specify a UTC time in whole seconds, which must be later than startTime. You can query data for up to 7 days at a time. The time range must include at least one time point aligned with period, and these time points cannot be later than the current time.
        self.end_time = end_time
        # For example, grouping by teamID allows you to view the metrics of each team separately. You can combine up to four different grouping keys. The available keys vary by metric. If not specified, the overall results for the query scope are returned.
        self.group_by_shrink = group_by_shrink
        # Specifies 1 to 16 different metric names in each request. For available metrics and their applicable scopes, see the monitoring metrics folder.
        # 
        # This parameter is required.
        self.metric_names_shrink = metric_names_shrink
        # Required for both single-point and time-series queries. In a time-series query, this parameter specifies the interval between adjacent data points in seconds. Valid values: 60, 300, 900, 1800, 3600, and 86400.
        # 
        # This parameter is required.
        self.period = period
        # The ID of the sandbox to query. You must also specify the teamID and templateID to which the sandbox belongs, and select a metric that supports querying by sandbox.
        self.sandbox_id = sandbox_id
        # Queries the number of sandboxes by sandbox edition. This parameter applies only to sandboxCount. Valid values: eco, std, pro, and ent.
        self.sandbox_plan = sandbox_plan
        # The start time for a time-series query, inclusive. Specify a UTC time accurate to seconds as shown in the example, and also specify endTime.
        self.start_time = start_time
        # Required when you query by team. If omitted, the metrics of the current account are queried. Account quotas and team quotas must be queried separately.
        self.team_id = team_id
        # The ID of the template to query. You must also specify the teamID to which the template belongs.
        self.template_id = template_id
        # The point in time for a single-point query. Specify the current or a past UTC time, accurate to seconds. If time, startTime, and endTime are omitted, the current time is queried.
        self.time = time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_time is not None:
            result['endTime'] = self.end_time

        if self.group_by_shrink is not None:
            result['groupBy'] = self.group_by_shrink

        if self.metric_names_shrink is not None:
            result['metricNames'] = self.metric_names_shrink

        if self.period is not None:
            result['period'] = self.period

        if self.sandbox_id is not None:
            result['sandboxID'] = self.sandbox_id

        if self.sandbox_plan is not None:
            result['sandboxPlan'] = self.sandbox_plan

        if self.start_time is not None:
            result['startTime'] = self.start_time

        if self.team_id is not None:
            result['teamID'] = self.team_id

        if self.template_id is not None:
            result['templateID'] = self.template_id

        if self.time is not None:
            result['time'] = self.time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')

        if m.get('groupBy') is not None:
            self.group_by_shrink = m.get('groupBy')

        if m.get('metricNames') is not None:
            self.metric_names_shrink = m.get('metricNames')

        if m.get('period') is not None:
            self.period = m.get('period')

        if m.get('sandboxID') is not None:
            self.sandbox_id = m.get('sandboxID')

        if m.get('sandboxPlan') is not None:
            self.sandbox_plan = m.get('sandboxPlan')

        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')

        if m.get('teamID') is not None:
            self.team_id = m.get('teamID')

        if m.get('templateID') is not None:
            self.template_id = m.get('templateID')

        if m.get('time') is not None:
            self.time = m.get('time')

        return self

