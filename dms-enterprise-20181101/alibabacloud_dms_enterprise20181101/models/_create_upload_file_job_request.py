# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateUploadFileJobRequest(DaraModel):
    def __init__(
        self,
        file_name: str = None,
        file_source: str = None,
        tid: int = None,
        upload_url: str = None,
    ):
        # The file name.
        # > The file name must end with .txt or .sql, such as test.txt or test.sql.
        # 
        # This parameter is required.
        self.file_name = file_name
        # The purpose of the uploaded attachment. Valid values:
        # - **datacorrect**: Data change ticket.
        # - **order_info_attachment**: Ticket attachment.
        # - **big-file**: Batch data import.
        # - **sqlreview**: SQL review.
        # 
        # This parameter is required.
        self.file_source = file_source
        # The tenant ID.
        # > You can call the [GetUserActiveTenant](https://help.aliyun.com/document_detail/198073.html) operation to obtain this parameter.
        self.tid = tid
        # The URL of the uploaded attachment. Only HTTP and HTTPS URLs are supported.
        # > You can upload an object to a bucket and obtain the shared URL of the object. For more information, see [Share objects](https://help.aliyun.com/document_detail/195674.html).
        # 
        # This parameter is required.
        self.upload_url = upload_url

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

        if self.upload_url is not None:
            result['UploadURL'] = self.upload_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FileName') is not None:
            self.file_name = m.get('FileName')

        if m.get('FileSource') is not None:
            self.file_source = m.get('FileSource')

        if m.get('Tid') is not None:
            self.tid = m.get('Tid')

        if m.get('UploadURL') is not None:
            self.upload_url = m.get('UploadURL')

        return self

