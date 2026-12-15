# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class CompleteProtectedOriginalUploadResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.CompleteProtectedOriginalUploadResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # 请求成功时返回 SUCCESS，失败时返回对应的错误码。
        self.code = code
        # 已登记的原件及当前加工状态。ORIGINAL_STORED 表示已保存原件但未发布加工结果。
        self.data = data
        # 本次请求返回的 HTTP 状态码。
        self.http_status_code = http_status_code
        # 请求的处理结果。请求失败时，可结合 code 查看原因。
        self.message = message
        # 本次请求的唯一标识。排查问题时，请提供此 ID。
        self.request_id = request_id
        # 返回 true 表示原件已合并并保存。请调用 ProcessProtectedOriginal 提交加工任务。
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.http_status_code is not None:
            result['httpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.success is not None:
            result['success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('data') is not None:
            temp_model = main_models.CompleteProtectedOriginalUploadResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('httpStatusCode') is not None:
            self.http_status_code = m.get('httpStatusCode')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        return self

class CompleteProtectedOriginalUploadResponseBodyData(DaraModel):
    def __init__(
        self,
        asset_id: str = None,
        chunk_configuration: main_models.CompleteProtectedOriginalUploadResponseBodyDataChunkConfiguration = None,
        chunk_count: int = None,
        content_type: str = None,
        created_at: str = None,
        enabled: bool = None,
        file_name: str = None,
        knowledge_base_id: str = None,
        last_error: main_models.CompleteProtectedOriginalUploadResponseBodyDataLastError = None,
        metadata: List[main_models.CompleteProtectedOriginalUploadResponseBodyDataMetadata] = None,
        name: str = None,
        published_result_available: bool = None,
        size_bytes: int = None,
        source_modified_time: int = None,
        source_type: str = None,
        source_uri: str = None,
        status: str = None,
        updated_at: str = None,
        workspace_id: str = None,
    ):
        # 资产的稳定 ID。新建时可指定；未指定 assetId 但提供 clientToken 时由平台按资源范围和 clientToken 稳定派生，两者均未提供时每次请求创建新资产。overwrite=true 可以为同一资产登记新的上传会话，新结果发布前继续使用旧发布版本。
        self.asset_id = asset_id
        # 本次资产处理使用的有效分块配置。上传显式配置优先于知识库默认值；后续知识库配置修改不改变该快照。
        self.chunk_configuration = chunk_configuration
        # 当前已发布结果的 Chunk 总数，首次发布前为 0；重新分块或编辑处理中仍统计已发布结果。
        self.chunk_count = chunk_count
        # 该资产上传原件的 MIME 类型。
        self.content_type = content_type
        # ISO 8601 UTC 时间。
        self.created_at = created_at
        # 禁用后不参与普通查看、检索和下载；管理接口仍受管理权限控制。
        self.enabled = enabled
        # 当前上传原件的文件名；修改显示名称不改变此值。
        self.file_name = file_name
        # 资产所属知识库。
        self.knowledge_base_id = knowledge_base_id
        # 当前上传或处理的脱敏错误；不含内部凭据、路径和运行标识。
        self.last_error = last_error
        # 已生效的完整元数据键值列表，含常量和系统变量结果；涉及检索投影的补丁在新结果发布前不覆盖旧生效值。
        self.metadata = metadata
        # 默认采用上传文件名，可通过 UpdateAsset 修改显示名称。
        self.name = name
        # 已发布版本存在且资产未禁用、未删除时为 true；重新分块或编辑失败时可能仍为 true，首次处理失败时为 false。
        self.published_result_available = published_result_available
        # 当前原件字节数；上传确认前不返回，确认后返回经 OSS HEAD 校验的实际大小。
        self.size_bytes = size_bytes
        # 源文件最后修改时间，UTC epoch 毫秒；未提供时不返回。
        self.source_modified_time = source_modified_time
        # 资产导入渠道，如 UPLOAD、OSS；由平台根据可信接入路径记录，不用于授予访问权限。
        self.source_type = source_type
        # 原件来源的 URI，仅用于溯源，不是下载授权，也不触发服务端抓取。
        self.source_uri = source_uri
        # 文档当前上传或处理状态。上传、重建和 Chunk 正文编辑均通过 GetAsset 轮询；PENDING 为等待处理，PROCESSING 为正在处理，完成发布后为 COMPLETED，最终失败为 FAILED 并返回 lastError。不表示某次历史请求的结果。首次处理失败没有可读结果；覆盖上传、重建或编辑期间以及失败后，已发布结果在启用和删除状态允许时仍可读。
        self.status = status
        # ISO 8601 UTC 时间。
        self.updated_at = updated_at
        # 资产所属工作空间。
        self.workspace_id = workspace_id

    def validate(self):
        if self.chunk_configuration:
            self.chunk_configuration.validate()
        if self.last_error:
            self.last_error.validate()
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

        if self.chunk_count is not None:
            result['chunkCount'] = self.chunk_count

        if self.content_type is not None:
            result['contentType'] = self.content_type

        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.enabled is not None:
            result['enabled'] = self.enabled

        if self.file_name is not None:
            result['fileName'] = self.file_name

        if self.knowledge_base_id is not None:
            result['knowledgeBaseId'] = self.knowledge_base_id

        if self.last_error is not None:
            result['lastError'] = self.last_error.to_map()

        result['metadata'] = []
        if self.metadata is not None:
            for k1 in self.metadata:
                result['metadata'].append(k1.to_map() if k1 else None)

        if self.name is not None:
            result['name'] = self.name

        if self.published_result_available is not None:
            result['publishedResultAvailable'] = self.published_result_available

        if self.size_bytes is not None:
            result['sizeBytes'] = self.size_bytes

        if self.source_modified_time is not None:
            result['sourceModifiedTime'] = self.source_modified_time

        if self.source_type is not None:
            result['sourceType'] = self.source_type

        if self.source_uri is not None:
            result['sourceUri'] = self.source_uri

        if self.status is not None:
            result['status'] = self.status

        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at

        if self.workspace_id is not None:
            result['workspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('assetId') is not None:
            self.asset_id = m.get('assetId')

        if m.get('chunkConfiguration') is not None:
            temp_model = main_models.CompleteProtectedOriginalUploadResponseBodyDataChunkConfiguration()
            self.chunk_configuration = temp_model.from_map(m.get('chunkConfiguration'))

        if m.get('chunkCount') is not None:
            self.chunk_count = m.get('chunkCount')

        if m.get('contentType') is not None:
            self.content_type = m.get('contentType')

        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')

        if m.get('knowledgeBaseId') is not None:
            self.knowledge_base_id = m.get('knowledgeBaseId')

        if m.get('lastError') is not None:
            temp_model = main_models.CompleteProtectedOriginalUploadResponseBodyDataLastError()
            self.last_error = temp_model.from_map(m.get('lastError'))

        self.metadata = []
        if m.get('metadata') is not None:
            for k1 in m.get('metadata'):
                temp_model = main_models.CompleteProtectedOriginalUploadResponseBodyDataMetadata()
                self.metadata.append(temp_model.from_map(k1))

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('publishedResultAvailable') is not None:
            self.published_result_available = m.get('publishedResultAvailable')

        if m.get('sizeBytes') is not None:
            self.size_bytes = m.get('sizeBytes')

        if m.get('sourceModifiedTime') is not None:
            self.source_modified_time = m.get('sourceModifiedTime')

        if m.get('sourceType') is not None:
            self.source_type = m.get('sourceType')

        if m.get('sourceUri') is not None:
            self.source_uri = m.get('sourceUri')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        if m.get('workspaceId') is not None:
            self.workspace_id = m.get('workspaceId')

        return self

class CompleteProtectedOriginalUploadResponseBodyDataMetadata(DaraModel):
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

class CompleteProtectedOriginalUploadResponseBodyDataLastError(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
    ):
        # 稳定的产品错误码；不返回内部任务标识、堆栈或存储地址。
        self.code = code
        # 可向用户展示的脱敏错误摘要。
        self.message = message

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.message is not None:
            result['message'] = self.message

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('message') is not None:
            self.message = m.get('message')

        return self

class CompleteProtectedOriginalUploadResponseBodyDataChunkConfiguration(DaraModel):
    def __init__(
        self,
        heading_level: int = None,
        max_chunk_size: int = None,
        overlap_size: int = None,
        preprocess_rules: main_models.CompleteProtectedOriginalUploadResponseBodyDataChunkConfigurationPreprocessRules = None,
        separator: str = None,
        strategy: str = None,
    ):
        # BY_HEADING 下必填且范围为 1 至 6。小于等于此级数的标题均作为边界；更深标题保留在正文，超长节按段落或句子回退，无标题文档退化为智能切分。其他策略忽略，由后端按策略校验。
        self.heading_level = heading_level
        # 1 至 6000 字符，沿用 EB 的字符长度口径，不是 Token 数；省略使用服务端默认值。
        self.max_chunk_size = max_chunk_size
        # 仅 BY_LENGTH 生效，单位为字符，缺省为 0；有效值须大于等于 0 且小于有效 maxChunkSize，重叠后仍不超过最大分块长度。其他策略忽略，由后端按策略校验。
        self.overlap_size = overlap_size
        # 切分前的文本预处理规则。
        self.preprocess_rules = preprocess_rules
        # BY_SEPARATOR 下必填且非空，按字面字符串整体匹配，不使用正则；其他策略忽略。
        self.separator = separator
        # 返回已保存的分块策略。AUTO 为自动分块，BY_SEPARATOR 为分隔符分块；BY_LENGTH 和 BY_HEADING 仅为历史配置兼容返回，新建或更新配置时一期仅接受 AUTO 和 BY_SEPARATOR。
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
            temp_model = main_models.CompleteProtectedOriginalUploadResponseBodyDataChunkConfigurationPreprocessRules()
            self.preprocess_rules = temp_model.from_map(m.get('preprocessRules'))

        if m.get('separator') is not None:
            self.separator = m.get('separator')

        if m.get('strategy') is not None:
            self.strategy = m.get('strategy')

        return self

class CompleteProtectedOriginalUploadResponseBodyDataChunkConfigurationPreprocessRules(DaraModel):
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

