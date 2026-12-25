# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetFunctionTrialStatusRequest(DaraModel):
    def __init__(
        self,
        function_name: str = None,
        resource_directory_account_id: int = None,
    ):
        # The name of the feature module. Valid values:
        # 
        # - trail_file_detect_api_reward: file detection API trial
        # - trail_honeypot_reward: honeypot trial
        # 
        # > This parameter is required. If it is not provided, the API returns an HTTP 400 error with the error code -101.
        self.function_name = function_name
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.function_name is not None:
            result['FunctionName'] = self.function_name

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FunctionName') is not None:
            self.function_name = m.get('FunctionName')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

