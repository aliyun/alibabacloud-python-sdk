# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitImageGenerationTaskForPartnerRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        items: str = None,
        measure: bool = None,
        site_id: str = None,
    ):
        # This parameter is required.
        self.client_token = client_token
        # This parameter is required.
        self.items = items
        # This parameter is required.
        self.measure = measure
        self.site_id = site_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.items is not None:
            result['Items'] = self.items

        if self.measure is not None:
            result['Measure'] = self.measure

        if self.site_id is not None:
            result['SiteId'] = self.site_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('Items') is not None:
            self.items = m.get('Items')

        if m.get('Measure') is not None:
            self.measure = m.get('Measure')

        if m.get('SiteId') is not None:
            self.site_id = m.get('SiteId')

        return self

