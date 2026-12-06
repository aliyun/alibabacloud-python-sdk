# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from darabonba.model import DaraModel

class BrandKnowledgeUpload(DaraModel):
    def __init__(
        self,
        document_id: str = None,
        expires_at: int = None,
        form_fields: Dict[str, str] = None,
        headers: Dict[str, str] = None,
        method: str = None,
        upload_url: str = None,
    ):
        # The knowledge base document ID.
        self.document_id = document_id
        # The expiration time of the temporary URL, in UNIX milliseconds.
        self.expires_at = expires_at
        # The fields to be submitted as-is during form upload.
        self.form_fields = form_fields
        # The HTTP request headers included in the upload request.
        self.headers = headers
        # The HTTP method used for uploading original documents.
        self.method = method
        # The temporary destination URL for uploading original documents.
        self.upload_url = upload_url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.document_id is not None:
            result['DocumentId'] = self.document_id

        if self.expires_at is not None:
            result['ExpiresAt'] = self.expires_at

        if self.form_fields is not None:
            result['FormFields'] = self.form_fields

        if self.headers is not None:
            result['Headers'] = self.headers

        if self.method is not None:
            result['Method'] = self.method

        if self.upload_url is not None:
            result['UploadUrl'] = self.upload_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DocumentId') is not None:
            self.document_id = m.get('DocumentId')

        if m.get('ExpiresAt') is not None:
            self.expires_at = m.get('ExpiresAt')

        if m.get('FormFields') is not None:
            self.form_fields = m.get('FormFields')

        if m.get('Headers') is not None:
            self.headers = m.get('Headers')

        if m.get('Method') is not None:
            self.method = m.get('Method')

        if m.get('UploadUrl') is not None:
            self.upload_url = m.get('UploadUrl')

        return self

