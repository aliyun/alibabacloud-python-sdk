# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_adb20211201 import models as main_models
from darabonba.model import DaraModel

class ListEdgeEvidenceResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListEdgeEvidenceResponseBodyData = None,
        request_id: str = None,
    ):
        # The lineage evidence and pagination cursor between the specified source object and target object.
        self.data = data
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.ListEdgeEvidenceResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListEdgeEvidenceResponseBodyData(DaraModel):
    def __init__(
        self,
        items: List[main_models.ListEdgeEvidenceResponseBodyDataItems] = None,
        next_process_id: str = None,
        source_object_name: str = None,
        target_object_name: str = None,
    ):
        # The list of evidence records on the current page, sorted in descending lexicographical order of ProcessId.
        self.items = items
        # The cursor for the next page. Pass this value to AfterProcessId to continue the query. This field is empty when no more pages are available.
        self.next_process_id = next_process_id
        # The canonical physical identifier of the source object.
        self.source_object_name = source_object_name
        # The canonical physical identifier of the target object.
        self.target_object_name = target_object_name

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

        if self.next_process_id is not None:
            result['NextProcessId'] = self.next_process_id

        if self.source_object_name is not None:
            result['SourceObjectName'] = self.source_object_name

        if self.target_object_name is not None:
            result['TargetObjectName'] = self.target_object_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.items = []
        if m.get('Items') is not None:
            for k1 in m.get('Items'):
                temp_model = main_models.ListEdgeEvidenceResponseBodyDataItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('NextProcessId') is not None:
            self.next_process_id = m.get('NextProcessId')

        if m.get('SourceObjectName') is not None:
            self.source_object_name = m.get('SourceObjectName')

        if m.get('TargetObjectName') is not None:
            self.target_object_name = m.get('TargetObjectName')

        return self

class ListEdgeEvidenceResponseBodyDataItems(DaraModel):
    def __init__(
        self,
        confidence: str = None,
        edge_type: str = None,
        event_time: str = None,
        process_id: str = None,
        sql_operation: str = None,
        update_time: int = None,
    ):
        # The inference confidence of the lineage relationship. HIGH indicates high confidence, and LOW indicates low confidence.
        self.confidence = confidence
        # The level of the lineage relationship. TABLE indicates the table level, and COLUMN indicates the column level.
        self.edge_type = edge_type
        # The time when the evidence was generated. The format is yyyy-MM-dd HH:mm:ss.SSS, accurate to milliseconds.
        self.event_time = event_time
        # The process ID of the lineage evidence. You can use this ID to call GetLineageEvidence to query the original SQL statement.
        self.process_id = process_id
        # The type of SQL operation that generated the lineage relationship. For example, INSERT_SELECT indicates that query results are written to the target table.
        self.sql_operation = sql_operation
        # The time when the record was last written. The value is a UNIX timestamp in milliseconds.
        self.update_time = update_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.confidence is not None:
            result['Confidence'] = self.confidence

        if self.edge_type is not None:
            result['EdgeType'] = self.edge_type

        if self.event_time is not None:
            result['EventTime'] = self.event_time

        if self.process_id is not None:
            result['ProcessId'] = self.process_id

        if self.sql_operation is not None:
            result['SqlOperation'] = self.sql_operation

        if self.update_time is not None:
            result['UpdateTime'] = self.update_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Confidence') is not None:
            self.confidence = m.get('Confidence')

        if m.get('EdgeType') is not None:
            self.edge_type = m.get('EdgeType')

        if m.get('EventTime') is not None:
            self.event_time = m.get('EventTime')

        if m.get('ProcessId') is not None:
            self.process_id = m.get('ProcessId')

        if m.get('SqlOperation') is not None:
            self.sql_operation = m.get('SqlOperation')

        if m.get('UpdateTime') is not None:
            self.update_time = m.get('UpdateTime')

        return self

