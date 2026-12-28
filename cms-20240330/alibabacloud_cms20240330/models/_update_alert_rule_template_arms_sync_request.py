# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateAlertRuleTemplateArmsSyncRequest(DaraModel):
    def __init__(
        self,
        lang: str = None,
        sync_region_id: str = None,
    ):
        # The business source (monitoring type). Valid values:
        # - CI: CloudInsight.
        # - CMS_ENT: Hybrid Cloud Monitoring.
        self.lang = lang
        # The region ID used to synchronize ARMS alert rule templates.
        self.sync_region_id = sync_region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.lang is not None:
            result['lang'] = self.lang

        if self.sync_region_id is not None:
            result['syncRegionId'] = self.sync_region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('lang') is not None:
            self.lang = m.get('lang')

        if m.get('syncRegionId') is not None:
            self.sync_region_id = m.get('syncRegionId')

        return self

