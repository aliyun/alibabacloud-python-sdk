# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateForecastAgentRequest(DaraModel):
    def __init__(
        self,
        data_region: str = None,
        dry_run: bool = None,
    ):
        # The region where the data lake resides.
        self.data_region = data_region
        # Specifies whether to enable the DryRun mode. Valid values:
        # 
        # - true: enables the DryRun mode.
        # - false (default): disables the DryRun mode.
        # 
        # The DryRun mode is used to test API calls and verify whether you have the required permissions on the corresponding resources and whether the request parameters are correctly configured. When the DryRun mode is enabled, KMS always returns a failure and the failure reason. The failure reasons include the following:
        # 
        # - DryRunOperationError: The request would succeed if the DryRun parameter is not specified.
        # - ValidationError: The parameters specified in the request are invalid.
        # - AccessDeniedError: You are not authorized to perform this operation on the KMS resource.
        self.dry_run = dry_run

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data_region is not None:
            result['DataRegion'] = self.data_region

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DataRegion') is not None:
            self.data_region = m.get('DataRegion')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        return self

