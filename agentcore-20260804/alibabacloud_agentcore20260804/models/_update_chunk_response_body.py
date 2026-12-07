# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class UpdateChunkResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.UpdateChunkResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The stable result code.
        self.code = code
        # For pure enable or disable operations, COMPLETED and the final state of each item are returned synchronously, indicating that the current write operation is complete. This does not change the original processing status of the asset or guarantee that concurrently published new results inherit the modifications. Polling is not required. When content is included, poll the current status of GetAsset until it reaches COMPLETED or FAILED. For failure reasons, see lastError. GetAsset does not accept clientToken or return chunkUpdate. ACCEPTED does not indicate completion.
        self.data = data
        # The actual HTTP status code.
        self.http_status_code = http_status_code
        # The desensitized result description.
        self.message = message
        # The request tracking ID.
        self.request_id = request_id
        # Indicates whether the request was successfully processed or accepted. Valid values: true: The request was successfully processed or accepted. For pure enable or disable operations, check the final result of each item. For content editing, wait for the asynchronous final state. false: The request was rejected due to token expiration, authentication failure, or resource status issues.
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
            temp_model = main_models.UpdateChunkResponseBodyData()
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

class UpdateChunkResponseBodyData(DaraModel):
    def __init__(
        self,
        asset_id: str = None,
        chunk_update: main_models.UpdateChunkResponseBodyDataChunkUpdate = None,
        knowledge_base_id: str = None,
        last_error: main_models.UpdateChunkResponseBodyDataLastError = None,
        published_result_available: bool = None,
        status: str = None,
        updated_at: str = None,
        workspace_id: str = None,
    ):
        # The target asset for processing.
        self.asset_id = asset_id
        # The itemized results returned by UpdateChunk or UpdateChunks. Synchronous enable or disable operations directly return the final results. Asynchronous content editing returns the acceptance results, and idempotent replays return the recorded request results. Query the current status of the document by calling GetAsset. GetAsset does not return this field. The itemized results are not represented by the top-level success parameter of the API operation.
        self.chunk_update = chunk_update
        # The target knowledge base.
        self.knowledge_base_id = knowledge_base_id
        # The desensitized error summary of the current processing.
        self.last_error = last_error
        # The availability of published results after considering disabled and tombstoned states.
        self.published_result_available = published_result_available
        # The acceptance or execution result of UpdateChunk or UpdateChunks. The COMPLETED status in the synchronous chunk enable or disable response only indicates that the current write operation is complete and does not change the original processing status of the asset. The acceptance and idempotent replay results of asynchronous content editing do not represent the current status of the document. Query the document status by calling GetAsset.
        self.status = status
        # The update time in ISO 8601 UTC format.
        self.updated_at = updated_at
        # The target workspace.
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
            temp_model = main_models.UpdateChunkResponseBodyDataChunkUpdate()
            self.chunk_update = temp_model.from_map(m.get('chunkUpdate'))

        if m.get('knowledgeBaseId') is not None:
            self.knowledge_base_id = m.get('knowledgeBaseId')

        if m.get('lastError') is not None:
            temp_model = main_models.UpdateChunkResponseBodyDataLastError()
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

class UpdateChunkResponseBodyDataLastError(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
    ):
        # The stable product error code. This does not return internal task identifiers, stack traces, or storage addresses.
        self.code = code
        # The desensitized error summary that can be displayed to users.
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

class UpdateChunkResponseBodyDataChunkUpdate(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        expires_at: str = None,
        failed_count: int = None,
        results: List[main_models.UpdateChunkResponseBodyDataChunkUpdateResults] = None,
        total_count: int = None,
    ):
        # The clientToken of the original UpdateChunk operation. This is returned only for asynchronous content editing and is used for idempotent retries. GetAsset does not accept or return clientToken. Pure enable or disable operations do not create asynchronous receipts. If the same token is reused with different parameters within the same asset, IdempotencyConflict is returned.
        self.client_token = client_token
        # The reserved expiration time for idempotent result retention. This field is not currently output and is not used as a basis for document status queries or automatic retries.
        self.expires_at = expires_at
        # The number of failed items in this request. When asynchronous content editing is still in the ACCEPTED state, a value of 0 does not indicate that the modification was successful.
        self.failed_count = failed_count
        # The itemized results of the current UpdateChunk or UpdateChunks operation. Synchronous enable or disable operations return SUCCEEDED or FAILED, and batch operations allow partial success. Content editing first returns ACCEPTED, and idempotent replays may return recorded processing results. Determine whether the current document is complete by checking the status returned by GetAsset. The itemized results are independent of the top-level success parameter.
        self.results = results
        # The number of chunks submitted in this request. The value is 1 for UpdateChunk, and 1 to 100 for UpdateChunks.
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
                temp_model = main_models.UpdateChunkResponseBodyDataChunkUpdateResults()
                self.results.append(temp_model.from_map(k1))

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class UpdateChunkResponseBodyDataChunkUpdateResults(DaraModel):
    def __init__(
        self,
        chunk_seq: int = None,
        failure_reason: str = None,
        status: str = None,
        success: bool = None,
    ):
        # The target sequence number for this modification.
        self.chunk_seq = chunk_seq
        # The desensitized reason for the failure. This does not include internal task, execution, or physical storage identifiers.
        self.failure_reason = failure_reason
        # The status of the item. ACCEPTED indicates that the content editing has been accepted but not completed. SUCCEEDED indicates that the pure enable or disable operation has been written to the target determined at the beginning of the request, or the content editing has been published. It is not guaranteed that concurrently published new results will inherit the enable or disable operations. FAILED indicates that the item was not completed.
        self.status = status
        # Indicates whether the item was executed successfully. This is returned only in the final state: true for SUCCEEDED, and false for FAILED. This is not returned for ACCEPTED. An accepted state cannot be treated as a successful write. This parameter is independent of the top-level success parameter, which indicates whether the request was accepted or queried successfully.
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

