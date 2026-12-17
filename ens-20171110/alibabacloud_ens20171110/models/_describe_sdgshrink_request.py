# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeSDGShrinkRequest(DaraModel):
    def __init__(
        self,
        page_number: int = None,
        page_size: int = None,
        sdgids_shrink: str = None,
        same_disk_id: bool = None,
    ):
        # The page number of the paging query.
        self.page_number = page_number
        # The number of entries per page for the paging query.
        # 
        # Default value: 10.
        self.page_size = page_size
        # The IDs of the SDGs to query. By default, all SDGs are queried.
        self.sdgids_shrink = sdgids_shrink
        # Specifies whether to query SDGs that use the same base disk as the specified SDG.
        # 
        # Valid values:
        # 
        # - **true**: Queries SDGs that use the same base disk. In this case, you must specify only one SDG ID in SDGIds.
        # - **false** (default): Does not filter by base disk and queries based on SDGIds.
        self.same_disk_id = same_disk_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.sdgids_shrink is not None:
            result['SDGIds'] = self.sdgids_shrink

        if self.same_disk_id is not None:
            result['SameDiskId'] = self.same_disk_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('SDGIds') is not None:
            self.sdgids_shrink = m.get('SDGIds')

        if m.get('SameDiskId') is not None:
            self.same_disk_id = m.get('SameDiskId')

        return self

