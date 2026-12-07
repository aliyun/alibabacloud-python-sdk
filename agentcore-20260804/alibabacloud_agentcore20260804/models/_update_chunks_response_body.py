# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class UpdateChunksResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.UpdateChunksResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        self.code = code
        # 同步返回 COMPLETED 表示本次写入结束，不改变资产原有处理状态；逐项返回 SUCCEEDED 或 FAILED，允许部分成功，不保证整批原子性或并发发布的新结果继承本次修改。无需轮询。
        self.data = data
        self.http_status_code = http_status_code
        self.message = message
        self.request_id = request_id
        # true 表示请求已处理，不表示每一项都成功；检查 results 和 failedCount。令牌过期或资源状态等整次拒绝时为 false。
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
            temp_model = main_models.UpdateChunksResponseBodyData()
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

class UpdateChunksResponseBodyData(DaraModel):
    def __init__(
        self,
        asset_id: str = None,
        chunk_update: main_models.UpdateChunksResponseBodyDataChunkUpdate = None,
        knowledge_base_id: str = None,
        last_error: main_models.UpdateChunksResponseBodyDataLastError = None,
        published_result_available: bool = None,
        status: str = None,
        updated_at: str = None,
        workspace_id: str = None,
    ):
        # 处理目标资产。
        self.asset_id = asset_id
        # UpdateChunk 或 UpdateChunks 返回的逐项结果。同步启停直接返回最终结果；异步内容编辑返回受理结果，幂等重放返回已记录的请求结果。文档当前状态通过 GetAsset 查询，GetAsset 不返回此字段。逐项结果不由接口顶层 success 表示。
        self.chunk_update = chunk_update
        # 目标知识库。
        self.knowledge_base_id = knowledge_base_id
        # 当前处理的脱敏错误摘要。
        self.last_error = last_error
        # 考虑禁用和墓碑后的已发布结果可用性。
        self.published_result_available = published_result_available
        # UpdateChunk 或 UpdateChunks 的受理或执行结果；同步 Chunk 启停响应的 COMPLETED 仅表示本次写入结束，不改变资产原处理状态。异步内容编辑的受理和幂等重放结果不代表文档当前状态，文档状态通过 GetAsset 查询。
        self.status = status
        # ISO 8601 UTC 时间。
        self.updated_at = updated_at
        # 目标工作空间。
        self.workspace_id = workspace_id

    def validate(self):
        if self.chunk_update:
            self.chunk_update.validate()
        if self.last_error:
            self.last_error.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asset_id is not None:
            result['assetId'] = self.asset_id

        if self.chunk_update is not None:
            result['chunkUpdate'] = self.chunk_update.to_map()

        if self.knowledge_base_id is not None:
            result['knowledgeBaseId'] = self.knowledge_base_id

        if self.last_error is not None:
            result['lastError'] = self.last_error.to_map()

        if self.published_result_available is not None:
            result['publishedResultAvailable'] = self.published_result_available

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

        if m.get('chunkUpdate') is not None:
            temp_model = main_models.UpdateChunksResponseBodyDataChunkUpdate()
            self.chunk_update = temp_model.from_map(m.get('chunkUpdate'))

        if m.get('knowledgeBaseId') is not None:
            self.knowledge_base_id = m.get('knowledgeBaseId')

        if m.get('lastError') is not None:
            temp_model = main_models.UpdateChunksResponseBodyDataLastError()
            self.last_error = temp_model.from_map(m.get('lastError'))

        if m.get('publishedResultAvailable') is not None:
            self.published_result_available = m.get('publishedResultAvailable')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        if m.get('workspaceId') is not None:
            self.workspace_id = m.get('workspaceId')

        return self

class UpdateChunksResponseBodyDataLastError(DaraModel):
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

class UpdateChunksResponseBodyDataChunkUpdate(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        expires_at: str = None,
        failed_count: int = None,
        results: List[main_models.UpdateChunksResponseBodyDataChunkUpdateResults] = None,
        total_count: int = None,
    ):
        # 仅异步内容编辑返回原 UpdateChunk 的 clientToken，用于幂等重试；GetAsset 不接收或返回 clientToken。纯启停不创建异步回执。同一资产内不同参数复用同 token 返回 IdempotencyConflict。
        self.client_token = client_token
        # 预留的幂等结果保留截止时间，当前未输出；不作为文档状态查询或自动重试的依据。
        self.expires_at = expires_at
        # 本次 FAILED 项数量；异步内容编辑仍为 ACCEPTED 时，不能将 0 视为修改成功。
        self.failed_count = failed_count
        # 本次 UpdateChunk 或 UpdateChunks 的逐项结果。纯启停同步返回 SUCCEEDED/FAILED，批量允许部分成功；内容编辑先返回 ACCEPTED，幂等重放可返回已记录的处理结果。当前文档是否完成通过 GetAsset 的 status 判断。逐项结果与顶层 success 独立。
        self.results = results
        # 本次提交的 Chunk 数量；UpdateChunk 为 1，UpdateChunks 为 1 至 100。
        self.total_count = total_count

    def validate(self):
        if self.results:
            for v1 in self.results:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['clientToken'] = self.client_token

        if self.expires_at is not None:
            result['expiresAt'] = self.expires_at

        if self.failed_count is not None:
            result['failedCount'] = self.failed_count

        result['results'] = []
        if self.results is not None:
            for k1 in self.results:
                result['results'].append(k1.to_map() if k1 else None)

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        if m.get('expiresAt') is not None:
            self.expires_at = m.get('expiresAt')

        if m.get('failedCount') is not None:
            self.failed_count = m.get('failedCount')

        self.results = []
        if m.get('results') is not None:
            for k1 in m.get('results'):
                temp_model = main_models.UpdateChunksResponseBodyDataChunkUpdateResults()
                self.results.append(temp_model.from_map(k1))

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class UpdateChunksResponseBodyDataChunkUpdateResults(DaraModel):
    def __init__(
        self,
        chunk_seq: int = None,
        failure_reason: str = None,
        status: str = None,
        success: bool = None,
    ):
        # 本次修改的目标序号。
        self.chunk_seq = chunk_seq
        # 失败时的脱敏原因；不包含内部任务、执行或物理存储标识。
        self.failure_reason = failure_reason
        # ACCEPTED 表示内容编辑已受理但未完成；SUCCEEDED 表示纯启停已写入请求开始确定的目标或内容编辑已发布；不承诺并发发布的新结果继承启停。FAILED 表示该项未完成。
        self.status = status
        # 仅终态返回：SUCCEEDED 为 true，FAILED 为 false；ACCEPTED 时不返回，不能将已受理当成写入成功。与表示请求受理或查询成功的接口顶层 success 独立。
        self.success = success

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.chunk_seq is not None:
            result['chunkSeq'] = self.chunk_seq

        if self.failure_reason is not None:
            result['failureReason'] = self.failure_reason

        if self.status is not None:
            result['status'] = self.status

        if self.success is not None:
            result['success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('chunkSeq') is not None:
            self.chunk_seq = m.get('chunkSeq')

        if m.get('failureReason') is not None:
            self.failure_reason = m.get('failureReason')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('success') is not None:
            self.success = m.get('success')

        return self

