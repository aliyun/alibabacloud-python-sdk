# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListSourceModelsRequest(DaraModel):
    def __init__(
        self,
        offset: int = None,
        project_name: str = None,
        region_id: str = None,
        size: int = None,
    ):
        # The start position of the query.
        self.offset = offset
        # The filter keyword for the project name. It is case-insensitive and matches substrings. Passing the full name also yields a match. If not specified, the results are not filtered by project name.
        self.project_name = project_name
        # The region ID used for exact filtering.
        self.region_id = region_id
        # The number of SourceModels to return per page. Valid values: 1 to 500.
        self.size = size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.offset is not None:
            result['offset'] = self.offset

        if self.project_name is not None:
            result['projectName'] = self.project_name

        if self.region_id is not None:
            result['regionId'] = self.region_id

        if self.size is not None:
            result['size'] = self.size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('offset') is not None:
            self.offset = m.get('offset')

        if m.get('projectName') is not None:
            self.project_name = m.get('projectName')

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        if m.get('size') is not None:
            self.size = m.get('size')

        return self

