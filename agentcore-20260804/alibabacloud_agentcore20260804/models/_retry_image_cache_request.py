# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class RetryImageCacheRequest(DaraModel):
    def __init__(
        self,
        body: main_models.RetryImageCacheRequestBody = None,
        client_token: str = None,
        region_id: str = None,
        workspace_id: str = None,
    ):
        # The retry image cache request body.
        self.body = body
        # The non-empty request identifier passed as a query parameter. The current implementation does not provide deduplication based on this identifier or guarantee the restoration of the original acceptance result.
        # 
        # This parameter is required.
        self.client_token = client_token
        # The product entry region. Pass this parameter as a query parameter. It must be consistent with the selected region endpoint and the workspace region.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The workspace ID.
        # 
        # This parameter is required.
        self.workspace_id = workspace_id

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body is not None:
            result['body'] = self.body.to_map()

        if self.client_token is not None:
            result['clientToken'] = self.client_token

        if self.region_id is not None:
            result['regionId'] = self.region_id

        if self.workspace_id is not None:
            result['workspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            temp_model = main_models.RetryImageCacheRequestBody()
            self.body = temp_model.from_map(m.get('body'))

        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        if m.get('workspaceId') is not None:
            self.workspace_id = m.get('workspaceId')

        return self

class RetryImageCacheRequestBody(DaraModel):
    def __init__(self):
        pass
    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        return self

