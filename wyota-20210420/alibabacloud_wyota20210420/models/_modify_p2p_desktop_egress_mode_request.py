# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyP2pDesktopEgressModeRequest(DaraModel):
    def __init__(
        self,
        desktop_id: str = None,
        egress_mode: str = None,
        region_id: str = None,
    ):
        # The instance ID of the cloud desktop.
        # 
        # This parameter is required.
        self.desktop_id = desktop_id
        # The egress mode for a single P2P desktop. Valid values: DIRECT (direct cloud egress) and BACKFLOW (user backflow).
        # 
        # This parameter is required.
        self.egress_mode = egress_mode
        # The region ID of the cloud desktop, such as cn-hangzhou.
        # 
        # This parameter is required.
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.desktop_id is not None:
            result['DesktopId'] = self.desktop_id

        if self.egress_mode is not None:
            result['EgressMode'] = self.egress_mode

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DesktopId') is not None:
            self.desktop_id = m.get('DesktopId')

        if m.get('EgressMode') is not None:
            self.egress_mode = m.get('EgressMode')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

