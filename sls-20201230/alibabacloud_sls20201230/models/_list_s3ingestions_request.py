# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListS3IngestionsRequest(DaraModel):
    def __init__(
        self,
        logstore: str = None,
        offset: int = None,
        size: int = None,
    ):
        # The name of the Logstore.
        self.logstore = logstore
        # The offset of the returned results in the entire centralized data storage. Default value: 0.
        self.offset = offset
        # The number of rows per page set in the Settings for paging during a paged query.
        self.size = size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.logstore is not None:
            result['logstore'] = self.logstore

        if self.offset is not None:
            result['offset'] = self.offset

        if self.size is not None:
            result['size'] = self.size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('logstore') is not None:
            self.logstore = m.get('logstore')

        if m.get('offset') is not None:
            self.offset = m.get('offset')

        if m.get('size') is not None:
            self.size = m.get('size')

        return self

