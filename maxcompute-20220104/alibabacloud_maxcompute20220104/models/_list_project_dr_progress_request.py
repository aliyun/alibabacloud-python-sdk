# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListProjectDrProgressRequest(DaraModel):
    def __init__(
        self,
        page_number: int = None,
        page_size: int = None,
        project_name: str = None,
        region: str = None,
    ):
        # The page number. Pages start from 1. Default value: 1.
        self.page_number = page_number
        # The maximum number of entries to return per page. Default value: 10. The value must be greater than 0. If the value exceeds 50, the system uses 50.
        self.page_size = page_size
        # Filters projects by name using fuzzy match. For example, if you specify sales, the system matches demo_sales_prod. If you omit this parameter, the system queries eligible projects in the current tenant and region.
        self.project_name = project_name
        # The region of the projects to query. The server obtains the region from the request context. You can omit this parameter.
        self.region = region

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.project_name is not None:
            result['projectName'] = self.project_name

        if self.region is not None:
            result['region'] = self.region

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('projectName') is not None:
            self.project_name = m.get('projectName')

        if m.get('region') is not None:
            self.region = m.get('region')

        return self

