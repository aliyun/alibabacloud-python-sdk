# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from darabonba.model import DaraModel

class GetRumSymbolFileParamsResponseBody(DaraModel):
    def __init__(
        self,
        form_data: Dict[str, str] = None,
        request_id: str = None,
        upload_url: str = None,
    ):
        # The collection of signature parameters required for form upload, including key, policy, x-oss-signature-version, x-oss-credential, x-oss-date, and x-oss-signature. The signatures in the examples are for illustration purposes only and cannot be used for actual uploads. Use the complete parameters returned by the operation.
        self.form_data = form_data
        # The ID of the request.
        self.request_id = request_id
        # The form upload URL for directly uploading the symbol file to OSS.
        self.upload_url = upload_url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form_data is not None:
            result['formData'] = self.form_data

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.upload_url is not None:
            result['uploadUrl'] = self.upload_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('formData') is not None:
            self.form_data = m.get('formData')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('uploadUrl') is not None:
            self.upload_url = m.get('uploadUrl')

        return self

