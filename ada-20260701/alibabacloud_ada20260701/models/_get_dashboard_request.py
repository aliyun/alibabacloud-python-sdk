# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetDashboardRequest(DaraModel):
    def __init__(
        self,
        dashboard_id: str = None,
        dashboard_version: str = None,
        include_content: bool = None,
        name: str = None,
    ):
        # The unique identifier of the dashboard to be queried.
        self.dashboard_id = dashboard_id
        # The version number of the dashboard.
        self.dashboard_version = dashboard_version
        # Specifies whether to return the version content.
        self.include_content = include_content
        # The URL name of the dashboard.
        self.name = name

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

        if self.include_content is not None:
            result['IncludeContent'] = self.include_content

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DashboardId') is not None:
            self.dashboard_id = m.get('DashboardId')

        if m.get('DashboardVersion') is not None:
            self.dashboard_version = m.get('DashboardVersion')

        if m.get('IncludeContent') is not None:
            self.include_content = m.get('IncludeContent')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

