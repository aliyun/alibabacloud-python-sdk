# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateAttachmentsUploadTaskRequest(DaraModel):
    def __init__(
        self,
        file_extension: str = None,
        source_name: str = None,
    ):
        # The lowercase file name extension without a leading dot. Supported formats include image formats (jpg, jpeg, png, bmp, and webp) and document and compressed archive formats (md, markdown, pdf, doc, docx, dot, dotx, docm, dotm, rtf, odt, xls, xlsx, xlsm, csv, tsv, ppt, pptx, potx, pptm, potm, ppsm, zip, tar, gz, tgz, bz2, and xz). The actual limits enforced by the server prevail. If the format is not allowed, HTTP 400 (InvalidParameter.FileExtensionNotAllowed) is returned.
        # 
        # This parameter is required.
        self.file_extension = file_extension
        # The original file name. We recommend that you include the file extension.
        # 
        # This parameter is required.
        self.source_name = source_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.file_extension is not None:
            result['fileExtension'] = self.file_extension

        if self.source_name is not None:
            result['sourceName'] = self.source_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileExtension') is not None:
            self.file_extension = m.get('fileExtension')

        if m.get('sourceName') is not None:
            self.source_name = m.get('sourceName')

        return self

