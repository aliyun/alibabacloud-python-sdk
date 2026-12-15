# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ExportScanResultShrinkRequest(DaraModel):
    def __init__(
        self,
        current_page: int = None,
        end_date: str = None,
        export_mode: str = None,
        export_name: str = None,
        page_size: int = None,
        query_shrink: str = None,
        region_id: str = None,
        resource_type: str = None,
        scene: str = None,
        sort_shrink: str = None,
        start_date: str = None,
    ):
        # The current page number.
        self.current_page = current_page
        # The end time of the query. Specify the time in the yyyy-MM-dd HH:mm:ss format.
        self.end_date = end_date
        # The export mode.
        self.export_mode = export_mode
        # The export name.
        self.export_name = export_name
        # The number of entries per page.
        self.page_size = page_size
        # The query content.
        self.query_shrink = query_shrink
        # The region ID.
        self.region_id = region_id
        # The resource type.
        self.resource_type = resource_type
        # The export scenario.
        self.scene = scene
        # The sort field.
        self.sort_shrink = sort_shrink
        # The start time of the query. Specify the time in the yyyy-MM-dd HH:mm:ss format.
        self.start_date = start_date

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.end_date is not None:
            result['EndDate'] = self.end_date

        if self.export_mode is not None:
            result['ExportMode'] = self.export_mode

        if self.export_name is not None:
            result['ExportName'] = self.export_name

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.query_shrink is not None:
            result['Query'] = self.query_shrink

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_type is not None:
            result['ResourceType'] = self.resource_type

        if self.scene is not None:
            result['Scene'] = self.scene

        if self.sort_shrink is not None:
            result['Sort'] = self.sort_shrink

        if self.start_date is not None:
            result['StartDate'] = self.start_date

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('EndDate') is not None:
            self.end_date = m.get('EndDate')

        if m.get('ExportMode') is not None:
            self.export_mode = m.get('ExportMode')

        if m.get('ExportName') is not None:
            self.export_name = m.get('ExportName')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Query') is not None:
            self.query_shrink = m.get('Query')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceType') is not None:
            self.resource_type = m.get('ResourceType')

        if m.get('Scene') is not None:
            self.scene = m.get('Scene')

        if m.get('Sort') is not None:
            self.sort_shrink = m.get('Sort')

        if m.get('StartDate') is not None:
            self.start_date = m.get('StartDate')

        return self

