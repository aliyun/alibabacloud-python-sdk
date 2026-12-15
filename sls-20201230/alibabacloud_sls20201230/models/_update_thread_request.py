# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from darabonba.model import DaraModel

class UpdateThreadRequest(DaraModel):
    def __init__(
        self,
        attributes: Dict[str, str] = None,
        status: str = None,
        title: str = None,
    ):
        # The updated custom attributes of the thread. Both keys and values are strings.
        self.attributes = attributes
        # The updated status of the thread. The valid values are the same as those of the status response parameter. For example, you can set this parameter to archived to archive the thread.
        self.status = status
        # The updated title of the thread.
        self.title = title

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attributes is not None:
            result['attributes'] = self.attributes

        if self.status is not None:
            result['status'] = self.status

        if self.title is not None:
            result['title'] = self.title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('attributes') is not None:
            self.attributes = m.get('attributes')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('title') is not None:
            self.title = m.get('title')

        return self

