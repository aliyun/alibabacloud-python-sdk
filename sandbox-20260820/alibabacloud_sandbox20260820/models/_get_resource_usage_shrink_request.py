# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetResourceUsageShrinkRequest(DaraModel):
    def __init__(
        self,
        end_time: str = None,
        granularity: str = None,
        group_by_shrink: str = None,
        sandbox_plan: str = None,
        snapshot_id: str = None,
        start_time: str = None,
        team_id: str = None,
        template_id: str = None,
        usage_names_shrink: str = None,
    ):
        # The end time of the query. This time is exclusive. Specify a full hour in UTC. The latest allowed time is the start of the current hour. You can query a maximum of 7 days at a time. The end time must be later than the start time.
        # 
        # This parameter is required.
        self.end_time = end_time
        # The granularity for aggregating usage. Set to All to view the cumulative usage for the entire query interval. Set to Hour to view hourly usage. Set to Day to aggregate usage every 24 hours from the start time. The last interval can be less than 24 hours.
        # 
        # This parameter is required.
        self.granularity = granularity
        # Specifies the keys by which to group the results. You can use any combination of teamID, templateID, snapshotID, and sandboxPlan. Each key can be specified only once. If this parameter is not specified, the results are aggregated for the entire query range. If you group by snapshotID, only the usage associated with snapshots is returned.
        self.group_by_shrink = group_by_shrink
        # The sandbox plan to query. Valid values: eco, std, pro, and ent.
        self.sandbox_plan = sandbox_plan
        # The ID of the snapshot for which you want to query historical usage.
        self.snapshot_id = snapshot_id
        # The start time of the query. This time is inclusive. Specify a full hour in UTC, such as 00:00 UTC.
        # 
        # This parameter is required.
        self.start_time = start_time
        # Specifies the team ID. Required when querying by team. If this parameter is omitted, the usage of the current account is queried.
        self.team_id = team_id
        # The ID of the template to query. You must also specify the teamID to which the template belongs.
        self.template_id = template_id
        # Specifies 1 to 8 different usage item names for each request. For available usage items, refer to the resource usage metrics catalog.
        # 
        # This parameter is required.
        self.usage_names_shrink = usage_names_shrink

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_time is not None:
            result['endTime'] = self.end_time

        if self.granularity is not None:
            result['granularity'] = self.granularity

        if self.group_by_shrink is not None:
            result['groupBy'] = self.group_by_shrink

        if self.sandbox_plan is not None:
            result['sandboxPlan'] = self.sandbox_plan

        if self.snapshot_id is not None:
            result['snapshotID'] = self.snapshot_id

        if self.start_time is not None:
            result['startTime'] = self.start_time

        if self.team_id is not None:
            result['teamID'] = self.team_id

        if self.template_id is not None:
            result['templateID'] = self.template_id

        if self.usage_names_shrink is not None:
            result['usageNames'] = self.usage_names_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')

        if m.get('granularity') is not None:
            self.granularity = m.get('granularity')

        if m.get('groupBy') is not None:
            self.group_by_shrink = m.get('groupBy')

        if m.get('sandboxPlan') is not None:
            self.sandbox_plan = m.get('sandboxPlan')

        if m.get('snapshotID') is not None:
            self.snapshot_id = m.get('snapshotID')

        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')

        if m.get('teamID') is not None:
            self.team_id = m.get('teamID')

        if m.get('templateID') is not None:
            self.template_id = m.get('templateID')

        if m.get('usageNames') is not None:
            self.usage_names_shrink = m.get('usageNames')

        return self

