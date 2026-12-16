# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetGitRepositoryLogResponseBody(DaraModel):
    def __init__(
        self,
        log_content: str = None,
        next_offset: int = None,
        request_id: str = None,
        total_length: int = None,
    ):
        # The log text segment.
        self.log_content = log_content
        # The byte offset for the next read.
        self.next_offset = next_offset
        # The request ID.
        self.request_id = request_id
        # The total number of bytes of the current log.
        self.total_length = total_length

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.log_content is not None:
            result['LogContent'] = self.log_content

        if self.next_offset is not None:
            result['NextOffset'] = self.next_offset

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_length is not None:
            result['TotalLength'] = self.total_length

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('LogContent') is not None:
            self.log_content = m.get('LogContent')

        if m.get('NextOffset') is not None:
            self.next_offset = m.get('NextOffset')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalLength') is not None:
            self.total_length = m.get('TotalLength')

        return self

