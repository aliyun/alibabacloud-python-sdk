# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_rdsai20250507 import models as main_models
from darabonba.model import DaraModel

class ListContextDatabaseSyncRunItemsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.ListContextDatabaseSyncRunItemsResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The error code.
        self.code = code
        # The returned data.
        self.data = data
        # The HTTP status code.
        self.http_status_code = http_status_code
        # The message.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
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
            result['Code'] = self.code

        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Data') is not None:
            temp_model = main_models.ListContextDatabaseSyncRunItemsResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class ListContextDatabaseSyncRunItemsResponseBodyData(DaraModel):
    def __init__(
        self,
        items: List[main_models.ListContextDatabaseSyncRunItemsResponseBodyDataItems] = None,
        page: int = None,
        page_size: int = None,
        total: int = None,
    ):
        # The data list.
        self.items = items
        # The page number, starting from 1.
        self.page = page
        # The number of entries per page.
        self.page_size = page_size
        # The total number of entries.
        self.total = total

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['Items'].append(k1.to_map() if k1 else None)

        if self.page is not None:
            result['Page'] = self.page

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.total is not None:
            result['Total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.items = []
        if m.get('Items') is not None:
            for k1 in m.get('Items'):
                temp_model = main_models.ListContextDatabaseSyncRunItemsResponseBodyDataItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('Page') is not None:
            self.page = m.get('Page')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Total') is not None:
            self.total = m.get('Total')

        return self

class ListContextDatabaseSyncRunItemsResponseBodyDataItems(DaraModel):
    def __init__(
        self,
        artifact_index: int = None,
        ctxdb_document_id: str = None,
        decision: str = None,
        decision_category: str = None,
        item_kind: str = None,
        link_hop: int = None,
        link_parent_provider_document_id: str = None,
        node_item_key: str = None,
        node_result: main_models.ListContextDatabaseSyncRunItemsResponseBodyDataItemsNodeResult = None,
        provider_document_id: str = None,
        reason: str = None,
        size_bytes: int = None,
        source_path: str = None,
        source_record_id: str = None,
        title: str = None,
        updated_at: str = None,
        write_state: str = None,
    ):
        # The document shard index.
        self.artifact_index = artifact_index
        # The ContextDB document ID.
        self.ctxdb_document_id = ctxdb_document_id
        # The fine-grained execution status of the current synchronization item, which indicates the processing result of a single document in this run. Common valid values include uploaded, uploaded-pending-review, upload-accepted, upload-busy, metadata-updating, metadata-updated, migrated, failed, source-failed, replace, warning, deferred, resume, skip, skipped, unsupported, and cancelled.
        self.decision = decision
        # The aggregated display status of the current synchronization item. Known mappings include success, failure, processing, and skipped. Unknown Decision values are passed through as-is.
        self.decision_category = decision_category
        # The item type. This field is returned only for source directory node items and is fixed to node. This field is not returned for document items.
        self.item_kind = item_kind
        # The number of link hops, which indicates how many levels of intra-document links the document has passed through from the user-selected scope to be brought into the current synchronization. The value starts from 1, and the upper limit is determined by the linkDepth parameter in the datasource config. If the same document is linked by multiple paths, the minimum number of hops is used. Documents within the user-selected scope, including child documents expanded along the folder, are not brought in by links, and null is returned.
        self.link_hop = link_hop
        # The document ID of the source parent document on the source side, which is the previous-hop document that contains the link in its body and brings this document into the current synchronization. This field is returned together with LinkHop. For documents within the user-selected scope, null is returned.
        self.link_parent_provider_document_id = link_parent_provider_document_id
        # The stable identifier of the source node, which is the SHA-256 digest of the source node key. The identifier remains the same for the same source directory node across multiple runs.
        self.node_item_key = node_item_key
        # The synchronization result of the source node. This field is returned only when result fields are available. It is not returned in the pending state.
        self.node_result = node_result
        # The source document ID.
        self.provider_document_id = provider_document_id
        # The processing reason or failure reason.
        self.reason = reason
        # The size in bytes.
        self.size_bytes = size_bytes
        # The source path.
        self.source_path = source_path
        # The source record ID.
        self.source_record_id = source_record_id
        # The title.
        self.title = title
        # The update time.
        self.updated_at = updated_at
        # The node write status. A value of pending indicates that the write operation on the destination side is not yet confirmed. A value of settled indicates that a conclusion has been reached in this run.
        self.write_state = write_state

    def validate(self):
        if self.node_result:
            self.node_result.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.artifact_index is not None:
            result['ArtifactIndex'] = self.artifact_index

        if self.ctxdb_document_id is not None:
            result['CtxdbDocumentId'] = self.ctxdb_document_id

        if self.decision is not None:
            result['Decision'] = self.decision

        if self.decision_category is not None:
            result['DecisionCategory'] = self.decision_category

        if self.item_kind is not None:
            result['ItemKind'] = self.item_kind

        if self.link_hop is not None:
            result['LinkHop'] = self.link_hop

        if self.link_parent_provider_document_id is not None:
            result['LinkParentProviderDocumentId'] = self.link_parent_provider_document_id

        if self.node_item_key is not None:
            result['NodeItemKey'] = self.node_item_key

        if self.node_result is not None:
            result['NodeResult'] = self.node_result.to_map()

        if self.provider_document_id is not None:
            result['ProviderDocumentId'] = self.provider_document_id

        if self.reason is not None:
            result['Reason'] = self.reason

        if self.size_bytes is not None:
            result['SizeBytes'] = self.size_bytes

        if self.source_path is not None:
            result['SourcePath'] = self.source_path

        if self.source_record_id is not None:
            result['SourceRecordId'] = self.source_record_id

        if self.title is not None:
            result['Title'] = self.title

        if self.updated_at is not None:
            result['UpdatedAt'] = self.updated_at

        if self.write_state is not None:
            result['WriteState'] = self.write_state

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ArtifactIndex') is not None:
            self.artifact_index = m.get('ArtifactIndex')

        if m.get('CtxdbDocumentId') is not None:
            self.ctxdb_document_id = m.get('CtxdbDocumentId')

        if m.get('Decision') is not None:
            self.decision = m.get('Decision')

        if m.get('DecisionCategory') is not None:
            self.decision_category = m.get('DecisionCategory')

        if m.get('ItemKind') is not None:
            self.item_kind = m.get('ItemKind')

        if m.get('LinkHop') is not None:
            self.link_hop = m.get('LinkHop')

        if m.get('LinkParentProviderDocumentId') is not None:
            self.link_parent_provider_document_id = m.get('LinkParentProviderDocumentId')

        if m.get('NodeItemKey') is not None:
            self.node_item_key = m.get('NodeItemKey')

        if m.get('NodeResult') is not None:
            temp_model = main_models.ListContextDatabaseSyncRunItemsResponseBodyDataItemsNodeResult()
            self.node_result = temp_model.from_map(m.get('NodeResult'))

        if m.get('ProviderDocumentId') is not None:
            self.provider_document_id = m.get('ProviderDocumentId')

        if m.get('Reason') is not None:
            self.reason = m.get('Reason')

        if m.get('SizeBytes') is not None:
            self.size_bytes = m.get('SizeBytes')

        if m.get('SourcePath') is not None:
            self.source_path = m.get('SourcePath')

        if m.get('SourceRecordId') is not None:
            self.source_record_id = m.get('SourceRecordId')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        if m.get('UpdatedAt') is not None:
            self.updated_at = m.get('UpdatedAt')

        if m.get('WriteState') is not None:
            self.write_state = m.get('WriteState')

        return self

class ListContextDatabaseSyncRunItemsResponseBodyDataItemsNodeResult(DaraModel):
    def __init__(
        self,
        display_name_conflict: bool = None,
        parent_conflict: bool = None,
        target_node_id: str = None,
        target_node_type: str = None,
    ):
        # Indicates whether the destination node name is inconsistent with the source and is retained. A value of true indicates that the user has modified the name and this run does not overwrite it.
        self.display_name_conflict = display_name_conflict
        # Indicates whether the destination node location is inconsistent with the source and is retained. A value of true indicates that the user has moved the parent directory of the node and this run does not overwrite it.
        self.parent_conflict = parent_conflict
        # The ID of the corresponding node, such as a folder or document, in the destination knowledge base.
        self.target_node_id = target_node_id
        # The destination node type. A value of FOLDER indicates a folder, and FILE indicates a document. This field is returned only when the write operation on the destination side is confirmed.
        self.target_node_type = target_node_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.display_name_conflict is not None:
            result['DisplayNameConflict'] = self.display_name_conflict

        if self.parent_conflict is not None:
            result['ParentConflict'] = self.parent_conflict

        if self.target_node_id is not None:
            result['TargetNodeId'] = self.target_node_id

        if self.target_node_type is not None:
            result['TargetNodeType'] = self.target_node_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DisplayNameConflict') is not None:
            self.display_name_conflict = m.get('DisplayNameConflict')

        if m.get('ParentConflict') is not None:
            self.parent_conflict = m.get('ParentConflict')

        if m.get('TargetNodeId') is not None:
            self.target_node_id = m.get('TargetNodeId')

        if m.get('TargetNodeType') is not None:
            self.target_node_type = m.get('TargetNodeType')

        return self

