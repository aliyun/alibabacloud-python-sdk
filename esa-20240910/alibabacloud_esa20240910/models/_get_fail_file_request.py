# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetFailFileRequest(DaraModel):
    def __init__(
        self,
        site_id: int = None,
        upload_id: int = None,
    ):
        # The site ID. You can obtain the site ID by calling the [ListSites](~~ListSites~~) operation.
        # >Notice: This parameter is required when you query failed files.
        self.site_id = site_id
        # The file upload task ID. You can obtain the task ID by calling the [UploadFile](https://help.aliyun.com/document_detail/2850466.html) operation to create an upload task, or by calling the [ListUploadTasks](https://help.aliyun.com/document_detail/2851127.html) operation to query existing tasks.
        # >Notice: This parameter is required. If it is not provided, the operation returns InvalidParameters(400). If a non-existent task ID is specified, the operation returns InvalidTaskId.Malformed(400).
        self.upload_id = upload_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.site_id is not None:
            result['SiteId'] = self.site_id

        if self.upload_id is not None:
            result['UploadId'] = self.upload_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('SiteId') is not None:
            self.site_id = m.get('SiteId')

        if m.get('UploadId') is not None:
            self.upload_id = m.get('UploadId')

        return self

