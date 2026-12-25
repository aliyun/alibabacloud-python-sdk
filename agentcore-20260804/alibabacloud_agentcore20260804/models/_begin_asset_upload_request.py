# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class BeginAssetUploadRequest(DaraModel):
    def __init__(
        self,
        body: main_models.BeginAssetUploadRequestBody = None,
        client_token: str = None,
    ):
        # 新建资产或为已有资产申请上传地址。
        # 
        # This parameter is required.
        self.body = body
        # 可选的幂等标识，最长 128 个字符，不能仅包含空白。仅对该资产最近一次上传请求有效。以相同标识重试时，请保持所有参数一致，否则返回 409。再次发起上传会替换前一次标识。
        self.client_token = client_token

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body is not None:
            result['body'] = self.body.to_map()

        if self.client_token is not None:
            result['clientToken'] = self.client_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            temp_model = main_models.BeginAssetUploadRequestBody()
            self.body = temp_model.from_map(m.get('body'))

        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        return self

class BeginAssetUploadRequestBody(DaraModel):
    def __init__(
        self,
        asset_id: str = None,
        chunk_configuration: main_models.BeginAssetUploadRequestBodyChunkConfiguration = None,
        content_type: str = None,
        file_name: str = None,
        metadata: List[main_models.BeginAssetUploadRequestBodyMetadata] = None,
        overwrite: bool = None,
        source_etag: str = None,
        source_modified_time: int = None,
        source_uri: str = None,
        tags: List[str] = None,
    ):
        # 资产标识。省略时自动生成。如果同时省略 clientToken，每次请求都将创建新资产。覆盖上传时请指定已有资产的 ID。
        self.asset_id = asset_id
        # 智能模式下请省略。自定义模式可设置本次上传的文档分块策略。支持 AUTO 和 BY_SEPARATOR。maxChunkSize 为 1 至 6000 个字符。省略时使用知识库默认配置。
        self.chunk_configuration = chunk_configuration
        # 原件 MIME 类型，省略时根据 fileName 推断。PUT 请求须原样携带响应 headers 中的 Content-Type。
        self.content_type = content_type
        # 原件文件名，最长 255 个字符，不得携带路径。新增和覆盖时，文件类型必须在知识库允许的上传范围内。多模态库的允许类型可通过 GetKnowledgeBase 返回的 multimodal.assetTypes 查看。图片支持 png、jpg、jpeg，音频支持 mp3、wav、m4a，视频支持 mp4、mov、webm。文档内嵌图片不受独立图片上传限制。
        # 
        # This parameter is required.
        self.file_name = file_name
        # 资产级元数据键值对，仅允许 metadataSchema 声明的字段，value 使用字符串表示并按字段类型校验。value 省略、为 null 或空字符串时视为未提供，按 schema 中的固定值或系统变量自动填充；客户端显式覆盖固定值或系统变量字段时由后端拒绝。
        self.metadata = metadata
        # 是否允许覆盖同一 assetId 的资产，默认为 false。设置为 true 时，若满足 sourceETag 的复用条件，则复用上传会话。
        self.overwrite = overwrite
        # 来源文件的版本标识，如源对象的 ETag，最长 1024 个字符，不能为空或仅包含空白。指定 assetId 和 overwrite=true 时，如果来源、版本、导入参数及处理配置均未改变，可复用当前有效会话。省略该字段则不按来源版本去重。
        self.source_etag = source_etag
        # 可选的上游源系统最后修改时间，epoch 毫秒，由客户声明、系统不核实；用于 SOURCE_MODIFIED_TIME 系统变量，不传时该变量为空，事件流导入时由系统维护。
        self.source_modified_time = source_modified_time
        # 可选的上游原件出处，最长 1024 个字符，由客户声明、系统不核实；用于 SOURCE_URI 系统变量，不传时该变量为空，事件流导入时由系统维护。
        self.source_uri = source_uri
        # 当前资产的标签，最多 64 个，每个为 1 至 128 个字符。重复标签会去重。覆盖上传时省略则保留已发布的标签。
        self.tags = tags

    def validate(self):
        if self.chunk_configuration:
            self.chunk_configuration.validate()
        if self.metadata:
            for v1 in self.metadata:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asset_id is not None:
            result['assetId'] = self.asset_id

        if self.chunk_configuration is not None:
            result['chunkConfiguration'] = self.chunk_configuration.to_map()

        if self.content_type is not None:
            result['contentType'] = self.content_type

        if self.file_name is not None:
            result['fileName'] = self.file_name

        result['metadata'] = []
        if self.metadata is not None:
            for k1 in self.metadata:
                result['metadata'].append(k1.to_map() if k1 else None)

        if self.overwrite is not None:
            result['overwrite'] = self.overwrite

        if self.source_etag is not None:
            result['sourceETag'] = self.source_etag

        if self.source_modified_time is not None:
            result['sourceModifiedTime'] = self.source_modified_time

        if self.source_uri is not None:
            result['sourceUri'] = self.source_uri

        if self.tags is not None:
            result['tags'] = self.tags

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('assetId') is not None:
            self.asset_id = m.get('assetId')

        if m.get('chunkConfiguration') is not None:
            temp_model = main_models.BeginAssetUploadRequestBodyChunkConfiguration()
            self.chunk_configuration = temp_model.from_map(m.get('chunkConfiguration'))

        if m.get('contentType') is not None:
            self.content_type = m.get('contentType')

        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')

        self.metadata = []
        if m.get('metadata') is not None:
            for k1 in m.get('metadata'):
                temp_model = main_models.BeginAssetUploadRequestBodyMetadata()
                self.metadata.append(temp_model.from_map(k1))

        if m.get('overwrite') is not None:
            self.overwrite = m.get('overwrite')

        if m.get('sourceETag') is not None:
            self.source_etag = m.get('sourceETag')

        if m.get('sourceModifiedTime') is not None:
            self.source_modified_time = m.get('sourceModifiedTime')

        if m.get('sourceUri') is not None:
            self.source_uri = m.get('sourceUri')

        if m.get('tags') is not None:
            self.tags = m.get('tags')

        return self

class BeginAssetUploadRequestBodyMetadata(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # metadataSchema 中声明的字段名；同一请求中不得重复。固定值及系统变量字段由服务端生成，不接受客户覆盖。
        # 
        # This parameter is required.
        self.key = key
        # 按 schema 类型解析的字符串。上传时省略或空值表示未赋值，由 schema 填充；UpdateAsset 中省略、null 或空串表示删除该 key，未提交的 key 保持不变。DATETIME 接受 ISO 8601 含时区、yyyy-MM-dd HH:mm:ss 或 yyyy-MM-dd。
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['key'] = self.key

        if self.value is not None:
            result['value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('key') is not None:
            self.key = m.get('key')

        if m.get('value') is not None:
            self.value = m.get('value')

        return self

class BeginAssetUploadRequestBodyChunkConfiguration(DaraModel):
    def __init__(
        self,
        heading_level: int = None,
        max_chunk_size: int = None,
        overlap_size: int = None,
        preprocess_rules: main_models.BeginAssetUploadRequestBodyChunkConfigurationPreprocessRules = None,
        separator: str = None,
        strategy: str = None,
    ):
        # 仅 BY_HEADING 生效。标题层级为 1 至 6，层级数字小于或等于该值的标题作为分块边界。
        self.heading_level = heading_level
        # 分块的最大字符数，取值为 1 至 6000。
        self.max_chunk_size = max_chunk_size
        # 仅 BY_LENGTH 生效。相邻分块的重叠字符数，取值大于等于 0 且小于 maxChunkSize，默认为 0。
        self.overlap_size = overlap_size
        # 切分前的文本预处理规则。
        self.preprocess_rules = preprocess_rules
        # BY_SEPARATOR 下必填且非空，按字面字符串整体匹配，不使用正则；其他策略忽略。
        self.separator = separator
        # 分块策略。AUTO 表示自动分块，BY_SEPARATOR 表示按分隔符分块。
        # 
        # This parameter is required.
        self.strategy = strategy

    def validate(self):
        if self.preprocess_rules:
            self.preprocess_rules.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.heading_level is not None:
            result['headingLevel'] = self.heading_level

        if self.max_chunk_size is not None:
            result['maxChunkSize'] = self.max_chunk_size

        if self.overlap_size is not None:
            result['overlapSize'] = self.overlap_size

        if self.preprocess_rules is not None:
            result['preprocessRules'] = self.preprocess_rules.to_map()

        if self.separator is not None:
            result['separator'] = self.separator

        if self.strategy is not None:
            result['strategy'] = self.strategy

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headingLevel') is not None:
            self.heading_level = m.get('headingLevel')

        if m.get('maxChunkSize') is not None:
            self.max_chunk_size = m.get('maxChunkSize')

        if m.get('overlapSize') is not None:
            self.overlap_size = m.get('overlapSize')

        if m.get('preprocessRules') is not None:
            temp_model = main_models.BeginAssetUploadRequestBodyChunkConfigurationPreprocessRules()
            self.preprocess_rules = temp_model.from_map(m.get('preprocessRules'))

        if m.get('separator') is not None:
            self.separator = m.get('separator')

        if m.get('strategy') is not None:
            self.strategy = m.get('strategy')

        return self

class BeginAssetUploadRequestBodyChunkConfigurationPreprocessRules(DaraModel):
    def __init__(
        self,
        remove_urls_and_emails: bool = None,
        replace_consecutive_whitespace: bool = None,
    ):
        # 是否在解析时删除 URL 和邮箱地址。
        self.remove_urls_and_emails = remove_urls_and_emails
        # 是否将连续空格、换行、制表符替换为单个空格。
        self.replace_consecutive_whitespace = replace_consecutive_whitespace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.remove_urls_and_emails is not None:
            result['removeUrlsAndEmails'] = self.remove_urls_and_emails

        if self.replace_consecutive_whitespace is not None:
            result['replaceConsecutiveWhitespace'] = self.replace_consecutive_whitespace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('removeUrlsAndEmails') is not None:
            self.remove_urls_and_emails = m.get('removeUrlsAndEmails')

        if m.get('replaceConsecutiveWhitespace') is not None:
            self.replace_consecutive_whitespace = m.get('replaceConsecutiveWhitespace')

        return self

