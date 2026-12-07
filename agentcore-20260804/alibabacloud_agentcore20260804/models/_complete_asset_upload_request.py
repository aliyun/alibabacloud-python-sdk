# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class CompleteAssetUploadRequest(DaraModel):
    def __init__(
        self,
        body: main_models.CompleteAssetUploadRequestBody = None,
    ):
        # Explicitly specifies the upload session returned by BeginAssetUpload to prevent delayed confirmations from affecting subsequent uploads.
        # 
        # This parameter is required.
        self.body = body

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

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            temp_model = main_models.CompleteAssetUploadRequestBody()
            self.body = temp_model.from_map(m.get('body'))

        return self

class CompleteAssetUploadRequestBody(DaraModel):
    def __init__(
        self,
        upload_id: str = None,
    ):
        # The uploadId returned by BeginAssetUpload. It must match the current upload session and the current upload target generation of the asset.
        # 
        # This parameter is required.
        self.upload_id = upload_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.upload_id is not None:
            result['uploadId'] = self.upload_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('uploadId') is not None:
            self.upload_id = m.get('uploadId')

        return self

