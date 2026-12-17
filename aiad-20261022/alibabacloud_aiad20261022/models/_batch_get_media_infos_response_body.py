# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_aiad20261022 import models as main_models
from darabonba.model import DaraModel

class BatchGetMediaInfosResponseBody(DaraModel):
    def __init__(
        self,
        ignored_list: List[str] = None,
        media_infos: List[main_models.BatchGetMediaInfosResponseBodyMediaInfos] = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The IDs of the media assets whose details are not returned in this request. The request can still be successful even if some IDs appear in this list.
        self.ignored_list = ignored_list
        # The media assets whose details can be returned, arranged in the relative order of the request. If the same visible media asset is requested multiple times, the corresponding duplicates appear in the result.
        self.media_infos = media_infos
        # The ID of the request.
        # 
        # This parameter is required.
        self.request_id = request_id
        # Indicates whether the query is successful. If the value is true, some media assets may still be listed in IgnoredList.
        # 
        # This parameter is required.
        self.success = success

    def validate(self):
        if self.media_infos:
            for v1 in self.media_infos:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ignored_list is not None:
            result['IgnoredList'] = self.ignored_list

        result['MediaInfos'] = []
        if self.media_infos is not None:
            for k1 in self.media_infos:
                result['MediaInfos'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IgnoredList') is not None:
            self.ignored_list = m.get('IgnoredList')

        self.media_infos = []
        if m.get('MediaInfos') is not None:
            for k1 in m.get('MediaInfos'):
                temp_model = main_models.BatchGetMediaInfosResponseBodyMediaInfos()
                self.media_infos.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class BatchGetMediaInfosResponseBodyMediaInfos(DaraModel):
    def __init__(
        self,
        cover_url: str = None,
        creation_time: int = None,
        duration_ms: int = None,
        dynamic_metadata: Dict[str, str] = None,
        file_name: str = None,
        file_size: int = None,
        file_url: str = None,
        height: int = None,
        media_id: str = None,
        media_type: str = None,
        source_type: str = None,
        status: str = None,
        title: str = None,
        watermark: main_models.BatchGetMediaInfosResponseBodyMediaInfosWatermark = None,
        width: int = None,
    ):
        # The temporary access URL of the media asset cover. This is provided when the media asset status is Normal and a cover exists.
        self.cover_url = cover_url
        # The creation time. It is a UNIX timestamp in milliseconds.
        self.creation_time = creation_time
        # The duration of the media asset in milliseconds. This can be empty if no duration is available.
        self.duration_ms = duration_ms
        # The additional attributes of the media asset. You can read the asset type through MediaAssetType, such as Image or Video. If this attribute is missing, treat it as a null value.
        self.dynamic_metadata = dynamic_metadata
        # The recommended file name for downloading, which usually consists of the display title and the file extension.
        self.file_name = file_name
        # The file size in bytes.
        self.file_size = file_size
        # The temporary access URL of the media asset file. This is provided only when the media asset status is Normal and an available URL exists. You can query it again after the URL expires.
        self.file_url = file_url
        # The height in pixels. This may be empty if detection is not completed.
        self.height = height
        # The business ID of the media asset.
        self.media_id = media_id
        # The media type, such as `image` or `video`.
        self.media_type = media_type
        # The source of the media asset. For example, LocalUpload indicates local upload, RemoteImport indicates import by URL, and Generation indicates output from a generation task.
        self.source_type = source_type
        # The current status of the media asset. For example, Normal indicates normal, Uploading indicates uploading, Processing indicates processing, and Blocked indicates restricted. For returned media assets that are not in the Normal status, the file URL, cover URL, and watermark information are unavailable.
        self.status = status
        # The display title. The extension is not included when the media asset is renamed.
        self.title = title
        # Returned when the original media asset is available and watermark processing information exists. If the status is PROCESSING, you can query it later. If the status is SUCCESS, you can read the watermarked version. If the status is FAILED, you can view the error message.
        self.watermark = watermark
        # The width in pixels. This may be empty if detection is not completed.
        self.width = width

    def validate(self):
        if self.watermark:
            self.watermark.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cover_url is not None:
            result['CoverUrl'] = self.cover_url

        if self.creation_time is not None:
            result['CreationTime'] = self.creation_time

        if self.duration_ms is not None:
            result['DurationMs'] = self.duration_ms

        if self.dynamic_metadata is not None:
            result['DynamicMetadata'] = self.dynamic_metadata

        if self.file_name is not None:
            result['FileName'] = self.file_name

        if self.file_size is not None:
            result['FileSize'] = self.file_size

        if self.file_url is not None:
            result['FileUrl'] = self.file_url

        if self.height is not None:
            result['Height'] = self.height

        if self.media_id is not None:
            result['MediaId'] = self.media_id

        if self.media_type is not None:
            result['MediaType'] = self.media_type

        if self.source_type is not None:
            result['SourceType'] = self.source_type

        if self.status is not None:
            result['Status'] = self.status

        if self.title is not None:
            result['Title'] = self.title

        if self.watermark is not None:
            result['Watermark'] = self.watermark.to_map()

        if self.width is not None:
            result['Width'] = self.width

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CoverUrl') is not None:
            self.cover_url = m.get('CoverUrl')

        if m.get('CreationTime') is not None:
            self.creation_time = m.get('CreationTime')

        if m.get('DurationMs') is not None:
            self.duration_ms = m.get('DurationMs')

        if m.get('DynamicMetadata') is not None:
            self.dynamic_metadata = m.get('DynamicMetadata')

        if m.get('FileName') is not None:
            self.file_name = m.get('FileName')

        if m.get('FileSize') is not None:
            self.file_size = m.get('FileSize')

        if m.get('FileUrl') is not None:
            self.file_url = m.get('FileUrl')

        if m.get('Height') is not None:
            self.height = m.get('Height')

        if m.get('MediaId') is not None:
            self.media_id = m.get('MediaId')

        if m.get('MediaType') is not None:
            self.media_type = m.get('MediaType')

        if m.get('SourceType') is not None:
            self.source_type = m.get('SourceType')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        if m.get('Watermark') is not None:
            temp_model = main_models.BatchGetMediaInfosResponseBodyMediaInfosWatermark()
            self.watermark = temp_model.from_map(m.get('Watermark'))

        if m.get('Width') is not None:
            self.width = m.get('Width')

        return self



class BatchGetMediaInfosResponseBodyMediaInfosWatermark(DaraModel):
    def __init__(
        self,
        cover_url: str = None,
        display_error_message: str = None,
        duration_ms: int = None,
        error_code: str = None,
        error_message: str = None,
        file_name: str = None,
        file_size: int = None,
        file_url: str = None,
        height: int = None,
        media_id: str = None,
        media_type: str = None,
        status: str = None,
        title: str = None,
        width: int = None,
    ):
        # The cover URL of the watermarked media asset. This may be omitted.
        self.cover_url = cover_url
        # The display error message for watermark failure.
        self.display_error_message = display_error_message
        # The duration of the watermarked version in milliseconds. This is returned when the watermark is available and the duration is obtained.
        self.duration_ms = duration_ms
        # The common error code for watermark failure. This is returned only when the watermark processing fails.
        self.error_code = error_code
        # The common English error message for watermark failure.
        self.error_message = error_message
        # The recommended download file name for the watermarked version. This is returned when the watermarked version is available.
        self.file_name = file_name
        # The file size in bytes. This is returned when the watermarked media asset is available and the corresponding information exists.
        self.file_size = file_size
        # The temporary access URL of the watermarked file. This is returned only when it is available. Query it again after it expires.
        self.file_url = file_url
        # The height in pixels. This is returned when the watermarked media asset is available and the corresponding information exists.
        self.height = height
        # The ID of the watermarked media asset. This is returned only when the watermark task is successful and both the original and watermarked media assets are available.
        self.media_id = media_id
        # The media type of the watermarked version.
        self.media_type = media_type
        # The watermark status. `PROCESSING` indicates that the watermark is being processed, `SUCCESS` indicates that the watermark is available, and `FAILED` indicates that the watermark processing failed.
        self.status = status
        # The display title of the watermarked media asset.
        self.title = title
        # The width in pixels. This is returned when the watermarked media asset is available and the corresponding information exists.
        self.width = width

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cover_url is not None:
            result['CoverUrl'] = self.cover_url

        if self.display_error_message is not None:
            result['DisplayErrorMessage'] = self.display_error_message

        if self.duration_ms is not None:
            result['DurationMs'] = self.duration_ms

        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        if self.file_name is not None:
            result['FileName'] = self.file_name

        if self.file_size is not None:
            result['FileSize'] = self.file_size

        if self.file_url is not None:
            result['FileUrl'] = self.file_url

        if self.height is not None:
            result['Height'] = self.height

        if self.media_id is not None:
            result['MediaId'] = self.media_id

        if self.media_type is not None:
            result['MediaType'] = self.media_type

        if self.status is not None:
            result['Status'] = self.status

        if self.title is not None:
            result['Title'] = self.title

        if self.width is not None:
            result['Width'] = self.width

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CoverUrl') is not None:
            self.cover_url = m.get('CoverUrl')

        if m.get('DisplayErrorMessage') is not None:
            self.display_error_message = m.get('DisplayErrorMessage')

        if m.get('DurationMs') is not None:
            self.duration_ms = m.get('DurationMs')

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        if m.get('FileName') is not None:
            self.file_name = m.get('FileName')

        if m.get('FileSize') is not None:
            self.file_size = m.get('FileSize')

        if m.get('FileUrl') is not None:
            self.file_url = m.get('FileUrl')

        if m.get('Height') is not None:
            self.height = m.get('Height')

        if m.get('MediaId') is not None:
            self.media_id = m.get('MediaId')

        if m.get('MediaType') is not None:
            self.media_type = m.get('MediaType')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        if m.get('Width') is not None:
            self.width = m.get('Width')

        return self

