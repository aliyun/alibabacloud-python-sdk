# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from darabonba.model import DaraModel

class RLJobSettings(DaraModel):
    def __init__(
        self,
        advanced_settings: Dict[str, Any] = None,
        business_user_id: str = None,
        caller: str = None,
        enable_rdma: bool = None,
        pipeline_id: str = None,
        tags: Dict[str, str] = None,
    ):
        # The key-value conventions for advanced settings inherited from DLC. Runtime values must be strings and keys cannot be empty. Whether specific options take effect depends on the support of the runtime environment.
        self.advanced_settings = advanced_settings
        # The ID of the user associated with the job, which follows the trusted caller rules of DLC.
        self.business_user_id = business_user_id
        # The caller identifier, which is consistent with DLC Settings.Caller.
        self.caller = caller
        # The RDMA configuration inherited from DLC, where its effectiveness depends on the quota and runtime environment.
        self.enable_rdma = enable_rdma
        # The workflow ID, which is consistent with DLC Settings.PipelineId.
        self.pipeline_id = pipeline_id
        # The DLC job tags, where the scenario uses rls.scene.
        self.tags = tags

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.advanced_settings is not None:
            result['AdvancedSettings'] = self.advanced_settings

        if self.business_user_id is not None:
            result['BusinessUserId'] = self.business_user_id

        if self.caller is not None:
            result['Caller'] = self.caller

        if self.enable_rdma is not None:
            result['EnableRDMA'] = self.enable_rdma

        if self.pipeline_id is not None:
            result['PipelineId'] = self.pipeline_id

        if self.tags is not None:
            result['Tags'] = self.tags

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AdvancedSettings') is not None:
            self.advanced_settings = m.get('AdvancedSettings')

        if m.get('BusinessUserId') is not None:
            self.business_user_id = m.get('BusinessUserId')

        if m.get('Caller') is not None:
            self.caller = m.get('Caller')

        if m.get('EnableRDMA') is not None:
            self.enable_rdma = m.get('EnableRDMA')

        if m.get('PipelineId') is not None:
            self.pipeline_id = m.get('PipelineId')

        if m.get('Tags') is not None:
            self.tags = m.get('Tags')

        return self

