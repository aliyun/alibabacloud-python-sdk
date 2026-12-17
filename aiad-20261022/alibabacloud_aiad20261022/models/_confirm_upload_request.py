# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ConfirmUploadRequest(DaraModel):
    def __init__(
        self,
        upload_record_id: str = None,
    ):
        # The upload record ID, which can be used to confirm the upload or reference the file.
        # 
        # This parameter is required.
        self.upload_record_id = upload_record_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.upload_record_id is not None:
            result['UploadRecordId'] = self.upload_record_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('UploadRecordId') is not None:
            self.upload_record_id = m.get('UploadRecordId')

        return self

