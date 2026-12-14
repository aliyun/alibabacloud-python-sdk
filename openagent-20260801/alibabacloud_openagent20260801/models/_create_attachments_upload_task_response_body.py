# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_openagent20260801 import models as main_models
from darabonba.model import DaraModel

class CreateAttachmentsUploadTaskResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.CreateAttachmentsUploadTaskResponseBodyData = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The session attachment upload task and direct upload credential information.
        # 
        # This parameter is required.
        self.data = data
        # The request ID, which is used to locate and troubleshoot issues.
        # 
        # This parameter is required.
        self.request_id = request_id
        # Indicates whether the request is successful. A value of true indicates success.
        # 
        # This parameter is required.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.success is not None:
            result['success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.CreateAttachmentsUploadTaskResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        return self

class CreateAttachmentsUploadTaskResponseBodyData(DaraModel):
    def __init__(
        self,
        expires_at: str = None,
        file_id: str = None,
        form_fields: Dict[str, str] = None,
        upload_url: str = None,
        workspace_path: str = None,
    ):
        # The expiration time of the credential or download URL, in ISO 8601 format (UTC).
        # 
        # This parameter is required.
        self.expires_at = expires_at
        # The ID of the attachment file, returned by the upload task creation API.
        # 
        # This parameter is required.
        self.file_id = file_id
        # The set of signature fields required for direct form-based upload. When uploading the file, you must submit all key-value pairs as form fields exactly as they are.
        # 
        # This parameter is required.
        self.form_fields = form_fields
        # The destination HTTPS URL for direct form-based upload of the file (HTTP POST multipart/form-data).
        # 
        # This parameter is required.
        self.upload_url = upload_url
        # The relative path of the file in the session workspace. This path is consistent with the workspacePath returned when the upload task is created.
        # 
        # This parameter is required.
        self.workspace_path = workspace_path

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.expires_at is not None:
            result['expiresAt'] = self.expires_at

        if self.file_id is not None:
            result['fileId'] = self.file_id

        if self.form_fields is not None:
            result['formFields'] = self.form_fields

        if self.upload_url is not None:
            result['uploadUrl'] = self.upload_url

        if self.workspace_path is not None:
            result['workspacePath'] = self.workspace_path

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('expiresAt') is not None:
            self.expires_at = m.get('expiresAt')

        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')

        if m.get('formFields') is not None:
            self.form_fields = m.get('formFields')

        if m.get('uploadUrl') is not None:
            self.upload_url = m.get('uploadUrl')

        if m.get('workspacePath') is not None:
            self.workspace_path = m.get('workspacePath')

        return self

