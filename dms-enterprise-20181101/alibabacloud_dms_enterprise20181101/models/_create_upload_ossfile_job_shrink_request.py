# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateUploadOSSFileJobShrinkRequest(DaraModel):
    def __init__(
        self,
        file_name: str = None,
        file_source: str = None,
        tid: int = None,
        upload_target_shrink: str = None,
    ):
        # The file name.
        # > The file name must end with .txt or .sql, such as test.txt.
        # 
        # This parameter is required.
        self.file_name = file_name
        # The purpose of uploading the attachment. Valid values:
        # - **datacorrect**: data change ticket
        # - **order_info_attachment**: ticket attachment
        # - **big-file**: batch data import
        # - **sqlreview**: SQL review
        # 
        # This parameter is required.
        self.file_source = file_source
        # The tenant ID.
        # > You can obtain the tenant ID by moving the pointer over the profile picture in the upper-right corner of the console. For more information, see [View tenant information](https://help.aliyun.com/document_detail/181330.html).
        self.tid = tid
        # The OSS information.
        # 
        # This parameter is required.
        self.upload_target_shrink = upload_target_shrink

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.file_name is not None:
            result['FileName'] = self.file_name

        if self.file_source is not None:
            result['FileSource'] = self.file_source

        if self.tid is not None:
            result['Tid'] = self.tid

        if self.upload_target_shrink is not None:
            result['UploadTarget'] = self.upload_target_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FileName') is not None:
            self.file_name = m.get('FileName')

        if m.get('FileSource') is not None:
            self.file_source = m.get('FileSource')

        if m.get('Tid') is not None:
            self.tid = m.get('Tid')

        if m.get('UploadTarget') is not None:
            self.upload_target_shrink = m.get('UploadTarget')

        return self

