# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class CommitAgentFileUploadRequest(DaraModel):
    def __init__(
        self,
        body: main_models.CommitAgentFileUploadRequestBody = None,
        service_endpoint_id: str = None,
    ):
        # The request parameters for submitting an agent file upload.
        # 
        # This parameter is required.
        self.body = body
        # The optional service endpoint ID. If omitted, the workspace of the current agent is selected. If specified, the file space of the endpoint is selected. The space used during submission is the same as the one used when the upload session was created.
        self.service_endpoint_id = service_endpoint_id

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

        if self.service_endpoint_id is not None:
            result['serviceEndpointId'] = self.service_endpoint_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            temp_model = main_models.CommitAgentFileUploadRequestBody()
            self.body = temp_model.from_map(m.get('body'))

        if m.get('serviceEndpointId') is not None:
            self.service_endpoint_id = m.get('serviceEndpointId')

        return self

class CommitAgentFileUploadRequestBody(DaraModel):
    def __init__(
        self,
        receipt: str = None,
    ):
        # The staging credential of the current upload session. Pass it back as is when submitting the publish request after a direct file upload.
        # 
        # This parameter is required.
        self.receipt = receipt

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.receipt is not None:
            result['receipt'] = self.receipt

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('receipt') is not None:
            self.receipt = m.get('receipt')

        return self

