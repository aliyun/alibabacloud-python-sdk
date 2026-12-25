# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetAlertRuleTemplateRequest(DaraModel):
    def __init__(
        self,
        id: int = None,
        lang: str = None,
        uuid: str = None,
    ):
        # The numeric ID of the alert rule template. The value must be an integer greater than 0. You must specify at least one of id and uuid. If both are specified and uuid is not empty, the query is performed based on uuid.
        self.id = id
        # The language identifier. This parameter is optional. The language of the returned content is based on the text stored in the template.
        self.lang = lang
        # The unique identifier of the alert rule template, which corresponds to the returned data.uuid. You must specify at least one of id and uuid. If both are specified and uuid is not empty, the query is performed based on uuid.
        self.uuid = uuid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['id'] = self.id

        if self.lang is not None:
            result['lang'] = self.lang

        if self.uuid is not None:
            result['uuid'] = self.uuid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('lang') is not None:
            self.lang = m.get('lang')

        if m.get('uuid') is not None:
            self.uuid = m.get('uuid')

        return self

