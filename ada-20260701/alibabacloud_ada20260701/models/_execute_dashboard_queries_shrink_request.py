# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ExecuteDashboardQueriesShrinkRequest(DaraModel):
    def __init__(
        self,
        auto_pin: bool = None,
        dashboard_id: str = None,
        dashboard_version: str = None,
        filter_values: str = None,
        query_ids_shrink: str = None,
        reuse_succeeded_results: bool = None,
    ):
        # Default value: `false`. If this parameter is set to `true` (only allowed for `EDIT` or `OWNER`), the results are automatically pinned to the target version and the current `FilterValues` are confirmed after all queries in the batch succeed. If the target is a published version, the data for readers is updated immediately.
        self.auto_pin = auto_pin
        # The unique identifier of the target dashboard.
        # 
        # This parameter is required.
        self.dashboard_id = dashboard_id
        # The saved dashboard version number to which the queries to be executed belong. The value is a positive integer string.
        # 
        # This parameter is required.
        self.dashboard_version = dashboard_version
        # The filter value mapping used for this execution. The value is a JSON object string where the key is `filterId`. The size cannot exceed 2 MiB. If this parameter is not specified, the saved filter values of the target version are used.
        self.filter_values = filter_values
        # The array of logical query IDs to be executed. You can specify 1 to 50 items, and duplicates are not allowed. If this parameter is omitted, all queries in the target version are executed.
        self.query_ids_shrink = query_ids_shrink
        # Specifies whether to reuse pinned successful results that have identical inputs. Default value: `false`. If this parameter is set to `true` and a reuse hit occurs, the corresponding item returns `Status: "REUSED"`. Only pinned results are reused, and unpinned executions are not reused. The `READ` role does not reuse author results.
        self.reuse_succeeded_results = reuse_succeeded_results

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auto_pin is not None:
            result['AutoPin'] = self.auto_pin

        if self.dashboard_id is not None:
            result['DashboardId'] = self.dashboard_id

        if self.dashboard_version is not None:
            result['DashboardVersion'] = self.dashboard_version

        if self.filter_values is not None:
            result['FilterValues'] = self.filter_values

        if self.query_ids_shrink is not None:
            result['QueryIds'] = self.query_ids_shrink

        if self.reuse_succeeded_results is not None:
            result['ReuseSucceededResults'] = self.reuse_succeeded_results

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AutoPin') is not None:
            self.auto_pin = m.get('AutoPin')

        if m.get('DashboardId') is not None:
            self.dashboard_id = m.get('DashboardId')

        if m.get('DashboardVersion') is not None:
            self.dashboard_version = m.get('DashboardVersion')

        if m.get('FilterValues') is not None:
            self.filter_values = m.get('FilterValues')

        if m.get('QueryIds') is not None:
            self.query_ids_shrink = m.get('QueryIds')

        if m.get('ReuseSucceededResults') is not None:
            self.reuse_succeeded_results = m.get('ReuseSucceededResults')

        return self

