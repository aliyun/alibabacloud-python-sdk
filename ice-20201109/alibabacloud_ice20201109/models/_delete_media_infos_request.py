# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteMediaInfosRequest(DaraModel):
    def __init__(
        self,
        delete_physical_files: bool = None,
        input_urls: str = None,
        media_ids: str = None,
    ):
        # Specifies whether to delete the physical files of the media assets. If the storage address of a media asset is a user-owned OSS bucket, you must authorize the AliyunICEDefaultRole service role in advance<props="china">. For more information, see [Delete recorded files (OSS authorization management)](https://www.alibabacloud.com/help/en/ims/user-guide/record#0737d9c437bmn).
        self.delete_physical_files = delete_physical_files
        # The URLs of the media assets to be deleted in the corresponding system. The files corresponding to the URLs must be registered in IMS first. Separate multiple URLs with commas (,). Two formats are supported: 1. http(s)://example-bucket.oss-cn-shanghai.aliyuncs.com/example.mp4? 2. OSS://example-bucket/example.mp4? In the second format, the default OSS region is the same as the service registration area.
        self.input_urls = input_urls
        # The IMS media asset IDs. Separate multiple IDs with commas (,). If the MediaIds parameter is empty, the InputURLs parameter must not be empty.
        self.media_ids = media_ids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.delete_physical_files is not None:
            result['DeletePhysicalFiles'] = self.delete_physical_files

        if self.input_urls is not None:
            result['InputURLs'] = self.input_urls

        if self.media_ids is not None:
            result['MediaIds'] = self.media_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DeletePhysicalFiles') is not None:
            self.delete_physical_files = m.get('DeletePhysicalFiles')

        if m.get('InputURLs') is not None:
            self.input_urls = m.get('InputURLs')

        if m.get('MediaIds') is not None:
            self.media_ids = m.get('MediaIds')

        return self

