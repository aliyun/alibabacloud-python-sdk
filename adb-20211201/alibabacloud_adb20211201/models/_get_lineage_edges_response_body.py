# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_adb20211201 import models as main_models
from darabonba.model import DaraModel

class GetLineageEdgesResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetLineageEdgesResponseBodyData = None,
        request_id: str = None,
    ):
        # The lineage relationships of the current object and its direct upstream and downstream objects.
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
            temp_model = main_models.GetLineageEdgesResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetLineageEdgesResponseBodyData(DaraModel):
    def __init__(
        self,
        downstream: List[main_models.GetLineageEdgesResponseBodyDataDownstream] = None,
        object_name: str = None,
        object_type: str = None,
        upstream: List[main_models.GetLineageEdgesResponseBodyDataUpstream] = None,
    ):
        # The list of direct downstream relationships. The source object of each relationship is the object queried in this request.
        self.downstream = downstream
        # The canonical physical identifier of the lineage object queried in this request.
        self.object_name = object_name
        # The object type. TABLE indicates a table, TABLE_COLUMN indicates a column in a table, VIEW indicates a view, and VIEW_COLUMN indicates a column in a view.
        self.object_type = object_type
        # The list of direct upstream relationships. The target object of each relationship is the object queried in this request.
        self.upstream = upstream

    def validate(self):
        if self.downstream:
            for v1 in self.downstream:
                 if v1:
                    v1.validate()
        if self.upstream:
            for v1 in self.upstream:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Downstream'] = []
        if self.downstream is not None:
            for k1 in self.downstream:
                result['Downstream'].append(k1.to_map() if k1 else None)

        if self.object_name is not None:
            result['ObjectName'] = self.object_name

        if self.object_type is not None:
            result['ObjectType'] = self.object_type

        result['Upstream'] = []
        if self.upstream is not None:
            for k1 in self.upstream:
                result['Upstream'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.downstream = []
        if m.get('Downstream') is not None:
            for k1 in m.get('Downstream'):
                temp_model = main_models.GetLineageEdgesResponseBodyDataDownstream()
                self.downstream.append(temp_model.from_map(k1))

        if m.get('ObjectName') is not None:
            self.object_name = m.get('ObjectName')

        if m.get('ObjectType') is not None:
            self.object_type = m.get('ObjectType')

        self.upstream = []
        if m.get('Upstream') is not None:
            for k1 in m.get('Upstream'):
                temp_model = main_models.GetLineageEdgesResponseBodyDataUpstream()
                self.upstream.append(temp_model.from_map(k1))

        return self

class GetLineageEdgesResponseBodyDataUpstream(DaraModel):
    def __init__(
        self,
        edge_type: str = None,
        evidence_count: int = None,
        last_event_time: str = None,
        source_catalog: str = None,
        source_object_name: str = None,
        source_schema: str = None,
        source_table: str = None,
        target_catalog: str = None,
        target_object_name: str = None,
        target_schema: str = None,
        target_table: str = None,
        update_time: int = None,
    ):
        # The level of the lineage relationship. TABLE indicates the table level, and COLUMN indicates the column level.
        self.edge_type = edge_type
        # The estimated cumulative number of historical evidence records for the relationship. Retries or replays may cause duplicate counting. The RecentSeconds parameter does not affect this value.
        self.evidence_count = evidence_count
        # The time when the last lineage event occurred for the relationship. The time is in the yyyy-MM-dd HH:mm:ss.SSS format, accurate to milliseconds.
        self.last_event_time = last_event_time
        # The name of the catalog to which the source object belongs.
        self.source_catalog = source_catalog
        # The canonical physical identifier of the source object. This value can be used as the SourceObjectName parameter in the ListEdgeEvidence operation.
        self.source_object_name = source_object_name
        # The name of the database to which the source object belongs.
        self.source_schema = source_schema
        # The name of the table or view corresponding to the source object.
        self.source_table = source_table
        # The name of the catalog to which the target object belongs.
        self.target_catalog = target_catalog
        # The canonical physical identifier of the target object. This value can be used as the TargetObjectName parameter in the ListEdgeEvidence operation.
        self.target_object_name = target_object_name
        # The name of the database to which the target object belongs.
        self.target_schema = target_schema
        # The name of the table or view corresponding to the target object.
        self.target_table = target_table
        # The time when the record was last written. The time is a UNIX timestamp in milliseconds.
        self.update_time = update_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.edge_type is not None:
            result['EdgeType'] = self.edge_type

        if self.evidence_count is not None:
            result['EvidenceCount'] = self.evidence_count

        if self.last_event_time is not None:
            result['LastEventTime'] = self.last_event_time

        if self.source_catalog is not None:
            result['SourceCatalog'] = self.source_catalog

        if self.source_object_name is not None:
            result['SourceObjectName'] = self.source_object_name

        if self.source_schema is not None:
            result['SourceSchema'] = self.source_schema

        if self.source_table is not None:
            result['SourceTable'] = self.source_table

        if self.target_catalog is not None:
            result['TargetCatalog'] = self.target_catalog

        if self.target_object_name is not None:
            result['TargetObjectName'] = self.target_object_name

        if self.target_schema is not None:
            result['TargetSchema'] = self.target_schema

        if self.target_table is not None:
            result['TargetTable'] = self.target_table

        if self.update_time is not None:
            result['UpdateTime'] = self.update_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EdgeType') is not None:
            self.edge_type = m.get('EdgeType')

        if m.get('EvidenceCount') is not None:
            self.evidence_count = m.get('EvidenceCount')

        if m.get('LastEventTime') is not None:
            self.last_event_time = m.get('LastEventTime')

        if m.get('SourceCatalog') is not None:
            self.source_catalog = m.get('SourceCatalog')

        if m.get('SourceObjectName') is not None:
            self.source_object_name = m.get('SourceObjectName')

        if m.get('SourceSchema') is not None:
            self.source_schema = m.get('SourceSchema')

        if m.get('SourceTable') is not None:
            self.source_table = m.get('SourceTable')

        if m.get('TargetCatalog') is not None:
            self.target_catalog = m.get('TargetCatalog')

        if m.get('TargetObjectName') is not None:
            self.target_object_name = m.get('TargetObjectName')

        if m.get('TargetSchema') is not None:
            self.target_schema = m.get('TargetSchema')

        if m.get('TargetTable') is not None:
            self.target_table = m.get('TargetTable')

        if m.get('UpdateTime') is not None:
            self.update_time = m.get('UpdateTime')

        return self

class GetLineageEdgesResponseBodyDataDownstream(DaraModel):
    def __init__(
        self,
        edge_type: str = None,
        evidence_count: int = None,
        last_event_time: str = None,
        source_catalog: str = None,
        source_object_name: str = None,
        source_schema: str = None,
        source_table: str = None,
        target_catalog: str = None,
        target_object_name: str = None,
        target_schema: str = None,
        target_table: str = None,
        update_time: int = None,
    ):
        # The level of the lineage relationship. TABLE indicates the table level, and COLUMN indicates the column level.
        self.edge_type = edge_type
        # The estimated cumulative number of historical evidence records for the relationship. Retries or replays may cause duplicate counting. The RecentSeconds parameter does not affect this value.
        self.evidence_count = evidence_count
        # The time when the last lineage event occurred for the relationship. The time is in the yyyy-MM-dd HH:mm:ss.SSS format, accurate to milliseconds.
        self.last_event_time = last_event_time
        # The name of the catalog to which the source object belongs.
        self.source_catalog = source_catalog
        # The canonical physical identifier of the source object. This value can be used as the SourceObjectName parameter in the ListEdgeEvidence operation.
        self.source_object_name = source_object_name
        # The name of the database to which the source object belongs.
        self.source_schema = source_schema
        # The name of the table or view corresponding to the source object.
        self.source_table = source_table
        # The name of the catalog to which the target object belongs.
        self.target_catalog = target_catalog
        # The canonical physical identifier of the target object. This value can be used as the TargetObjectName parameter in the ListEdgeEvidence operation.
        self.target_object_name = target_object_name
        # The name of the database to which the target object belongs.
        self.target_schema = target_schema
        # The name of the table or view corresponding to the target object.
        self.target_table = target_table
        # The time when the record was last written. The time is a UNIX timestamp in milliseconds.
        self.update_time = update_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.edge_type is not None:
            result['EdgeType'] = self.edge_type

        if self.evidence_count is not None:
            result['EvidenceCount'] = self.evidence_count

        if self.last_event_time is not None:
            result['LastEventTime'] = self.last_event_time

        if self.source_catalog is not None:
            result['SourceCatalog'] = self.source_catalog

        if self.source_object_name is not None:
            result['SourceObjectName'] = self.source_object_name

        if self.source_schema is not None:
            result['SourceSchema'] = self.source_schema

        if self.source_table is not None:
            result['SourceTable'] = self.source_table

        if self.target_catalog is not None:
            result['TargetCatalog'] = self.target_catalog

        if self.target_object_name is not None:
            result['TargetObjectName'] = self.target_object_name

        if self.target_schema is not None:
            result['TargetSchema'] = self.target_schema

        if self.target_table is not None:
            result['TargetTable'] = self.target_table

        if self.update_time is not None:
            result['UpdateTime'] = self.update_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EdgeType') is not None:
            self.edge_type = m.get('EdgeType')

        if m.get('EvidenceCount') is not None:
            self.evidence_count = m.get('EvidenceCount')

        if m.get('LastEventTime') is not None:
            self.last_event_time = m.get('LastEventTime')

        if m.get('SourceCatalog') is not None:
            self.source_catalog = m.get('SourceCatalog')

        if m.get('SourceObjectName') is not None:
            self.source_object_name = m.get('SourceObjectName')

        if m.get('SourceSchema') is not None:
            self.source_schema = m.get('SourceSchema')

        if m.get('SourceTable') is not None:
            self.source_table = m.get('SourceTable')

        if m.get('TargetCatalog') is not None:
            self.target_catalog = m.get('TargetCatalog')

        if m.get('TargetObjectName') is not None:
            self.target_object_name = m.get('TargetObjectName')

        if m.get('TargetSchema') is not None:
            self.target_schema = m.get('TargetSchema')

        if m.get('TargetTable') is not None:
            self.target_table = m.get('TargetTable')

        if m.get('UpdateTime') is not None:
            self.update_time = m.get('UpdateTime')

        return self

