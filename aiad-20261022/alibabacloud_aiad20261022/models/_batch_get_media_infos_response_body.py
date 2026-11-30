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
        # 未能返回详情的媒资 ID 列表。
        self.ignored_list = ignored_list
        # 媒资详情列表。
        self.media_infos = media_infos
        # 本次请求标识。
        # 
        # This parameter is required.
        self.request_id = request_id
        # 成功响应固定为 true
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
        # 封面临时访问地址。
        self.cover_url = cover_url
        # 创建时间，Unix 毫秒时间戳。 单位毫秒（宽高不在此列）。
        self.creation_time = creation_time
        # 媒体或灵感时长，毫秒。 单位毫秒（宽高不在此列）。
        self.duration_ms = duration_ms
        # 可见动态元数据；默认仅允许的产品字段，不是任意内部元数据。
        self.dynamic_metadata = dynamic_metadata
        # 文件名；媒资查询结果中为可下载名称。
        self.file_name = file_name
        # 文件大小，字节。
        self.file_size = file_size
        # 文件临时访问地址；不要视为永久 URL，失效后重新查询。
        self.file_url = file_url
        # 像素高度；尚未探测完成时可能为空。
        self.height = height
        # 媒资业务 ID。
        self.media_id = media_id
        # 媒体类型；模型配置使用 image/video，媒资返回值以实际上游为准。
        self.media_type = media_type
        # 来源类型；取值按对应模块定义。
        self.source_type = source_type
        # 状态；不同模块的枚举见状态说明。
        self.status = status
        # 展示标题；媒资改名时不带扩展名。
        self.title = title
        # 独立水印处理信息。POP 保留外层原始媒资并附带本对象；水印功能关闭或没有映射记录时省略。本对象的成功或失败不改变原任务计费结算。
        self.watermark = watermark
        # 像素宽度；尚未探测完成时可能为空。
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
        # 水印媒资封面地址，可能省略。
        self.cover_url = cover_url
        # 水印失败的展示错误信息。
        self.display_error_message = display_error_message
        # 时长，毫秒。水印媒资可用且对应信息存在时返回。
        self.duration_ms = duration_ms
        # 水印失败的公共错误码，仅失败时返回。
        self.error_code = error_code
        # 水印失败的公共英文错误信息。
        self.error_message = error_message
        # 水印媒资文件名。
        self.file_name = file_name
        # 文件大小，字节。水印媒资可用且对应信息存在时返回。
        self.file_size = file_size
        # 水印文件临时访问地址，仅可用时返回，失效后重新查询。
        self.file_url = file_url
        # 像素高度。水印媒资可用且对应信息存在时返回。
        self.height = height
        # 水印媒资 ID；仅水印任务成功且原始/水印媒资均可用时返回。
        self.media_id = media_id
        # 水印媒资类型，使用媒资服务的返回值。
        self.media_type = media_type
        # 水印交付状态：PROCESSING 处理中、SUCCESS 可用、FAILED 失败；与外层原始媒资状态独立。
        self.status = status
        # 水印媒资展示标题。
        self.title = title
        # 像素宽度。水印媒资可用且对应信息存在时返回。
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

