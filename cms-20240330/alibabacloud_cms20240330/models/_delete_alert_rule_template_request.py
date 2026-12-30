# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteAlertRuleTemplateRequest(DaraModel):
    def __init__(
        self,
        force_delete: str = None,
        id: int = None,
        lang: str = None,
        uuid: str = None,
    ):
        # Specifies whether to force delete the custom alert rule template. If this parameter is set to `false`, the deletion is blocked if alert rule application records exist. If this parameter is set to `true`, this restriction is bypassed.
        self.force_delete = force_delete
        # The primary key ID of the custom alert rule template to be deleted. The value must be a positive integer.
        self.id = id
        # The business source (monitoring type). Valid values:
        # - CI: CloudInsight.
        # - CMS_ENT: Hybrid Cloud Monitoring.
        self.lang = lang
        # The template UUID.
        self.uuid = uuid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.force_delete is not None:
            result['forceDelete'] = self.force_delete

        if self.id is not None:
            result['id'] = self.id

        if self.lang is not None:
            result['lang'] = self.lang

        if self.uuid is not None:
            result['uuid'] = self.uuid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('forceDelete') is not None:
            self.force_delete = m.get('forceDelete')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('lang') is not None:
            self.lang = m.get('lang')

        if m.get('uuid') is not None:
            self.uuid = m.get('uuid')

        return self

