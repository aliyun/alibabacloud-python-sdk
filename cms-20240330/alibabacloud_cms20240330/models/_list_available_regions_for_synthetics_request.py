# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListAvailableRegionsForSyntheticsRequest(DaraModel):
    def __init__(
        self,
        related_service: str = None,
    ):
        # The identifier of the associated service, which is used to filter the regions available for synthetic monitoring. Separate multiple identifiers with commas (`,`). The returned list of regions depends on the service configuration and may be empty.
        self.related_service = related_service

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.related_service is not None:
            result['relatedService'] = self.related_service

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('relatedService') is not None:
            self.related_service = m.get('relatedService')

        return self

