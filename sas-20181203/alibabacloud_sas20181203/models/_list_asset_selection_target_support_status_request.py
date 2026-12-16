# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ListAssetSelectionTargetSupportStatusRequest(DaraModel):
    def __init__(
        self,
        business_type: str = None,
        lang: str = None,
        target_list: List[str] = None,
    ):
        # The business type of asset selection. Valid values:
        # - **TEST**: Testing.
        # - **AGENTLESS_CYCLE_CONFIG**: Agentless periodic scan configuration.
        # - **VIRUS_SCAN_CYCLE_CONFIG**: Periodic virus scan configuration.
        # - **VIRUS_SCAN_CYCLE_SYSTEM_CONFIG**: Periodic virus scan configuration for system paths.
        # - **VIRUS_SCAN_CYCLE_CUSTOM_CONFIG**: Periodic virus scan configuration for custom paths.
        # - **VIRUS_SCAN_ONCE_TASK**: One-time virus scan task.
        # - **COMMON_GT_BASIC_ONCE_SELECTION**: General paid asset selection.
        # - **FILE_PROTECT_RULE_SWITCH_TYPE_[ID]**: Core file monitoring.
        # - **AGENTLESS_SCAN_CYCLE_CONFIG_INSTANCE**: Agentless detection configuration.
        # - **CSPM_CHECK_SCOPE_CONFIG**: Cloud Security Posture Management (CSPM) check scope configuration.
        # - **AGENTLESS_SCAN_ONCE_TASK_[ID]**: One-time agentless detection task.
        # - **UNKNOWN_THREAT_DETECT_CONFIG_[ID]**: Unknown threat detection (EDR) configuration.
        # For values with [ID], append the specific configuration ID. Currently, support verification applies only to the UNKNOWN_THREAT_DETECT_CONFIG_ prefix. All other types are supported by default.
        self.business_type = business_type
        # The language of the request and response. Default value: **zh**. Valid values:
        # - **zh**: Chinese.
        # - **en**: English.
        self.lang = lang
        # The list of assets to query. You can specify up to 100 assets. If this parameter is empty, an empty list is returned. The assets must belong to the current account.
        self.target_list = target_list

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.business_type is not None:
            result['BusinessType'] = self.business_type

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.target_list is not None:
            result['TargetList'] = self.target_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessType') is not None:
            self.business_type = m.get('BusinessType')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('TargetList') is not None:
            self.target_list = m.get('TargetList')

        return self

