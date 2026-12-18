# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class PublishDashboardVersionRequest(DaraModel):
    def __init__(
        self,
        dashboard_id: str = None,
        dashboard_version: str = None,
        expected_revision: str = None,
    ):
        # The unique identifier of the target dashboard.
        # 
        # This parameter is required.
        self.dashboard_id = dashboard_id
        # The version number of the dashboard to publish externally. This value is a string representing a positive integer.
        # 
        # This parameter is required.
        self.dashboard_version = dashboard_version
        # Pass the current Revision of the dashboard as-is for optimistic lock validation. Returns 409 Conflict.ResourceVersion if the value does not match.
        # 
        # This parameter is required.
        self.expected_revision = expected_revision

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dashboard_id is not None:
            result['DashboardId'] = self.dashboard_id

        if self.dashboard_version is not None:
            result['DashboardVersion'] = self.dashboard_version

        if self.expected_revision is not None:
            result['ExpectedRevision'] = self.expected_revision

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DashboardId') is not None:
            self.dashboard_id = m.get('DashboardId')

        if m.get('DashboardVersion') is not None:
            self.dashboard_version = m.get('DashboardVersion')

        if m.get('ExpectedRevision') is not None:
            self.expected_revision = m.get('ExpectedRevision')

        return self

