# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListCrossRegionReplicationsRequest(DaraModel):
    def __init__(
        self,
        backup_region: str = None,
        marker: int = None,
        max_item: int = None,
        page_number: int = None,
        page_size: int = None,
        project_name: str = None,
        tenant_id: str = None,
    ):
        # The ID of the backup region. If this parameter is omitted or left empty, the query scope includes all backup regions that meet the other conditions.
        self.backup_region = backup_region
        # A legacy compatibility parameter. You can omit this parameter. Passing a value for this parameter does not change the query start point. Use pageNumber to specify the page number.
        self.marker = marker
        # A legacy compatibility parameter. You can omit this parameter. Passing a value for this parameter does not change the number of entries per page. Use pageSize to specify the number of entries per page.
        self.max_item = max_item
        # The page number. Pages start from 1. Default value: 1.
        self.page_number = page_number
        # The maximum number of tasks to return per page. Default value: 10. The value must be greater than 0. If the value exceeds 50, it is processed as 50.
        self.page_size = page_size
        # The name of the source MaxCompute project. The name is matched exactly. If this parameter is omitted or left empty, the query scope includes all projects that meet the other conditions.
        self.project_name = project_name
        # The tenant ID, which is used to filter the replication tasks of the tenant. If this parameter is omitted or left empty, the tenant ID corresponding to the current request identity is used.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.backup_region is not None:
            result['backupRegion'] = self.backup_region

        if self.marker is not None:
            result['marker'] = self.marker

        if self.max_item is not None:
            result['maxItem'] = self.max_item

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.project_name is not None:
            result['projectName'] = self.project_name

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('backupRegion') is not None:
            self.backup_region = m.get('backupRegion')

        if m.get('marker') is not None:
            self.marker = m.get('marker')

        if m.get('maxItem') is not None:
            self.max_item = m.get('maxItem')

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('projectName') is not None:
            self.project_name = m.get('projectName')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

