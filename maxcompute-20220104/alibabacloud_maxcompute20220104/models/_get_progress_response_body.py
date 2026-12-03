# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class GetProgressResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetProgressResponseBodyData = None,
        request_id: str = None,
    ):
        # The paging query results.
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
            result['data'] = self.data.to_map()

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.GetProgressResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class GetProgressResponseBodyData(DaraModel):
    def __init__(
        self,
        object_list: List[main_models.GetProgressResponseBodyDataObjectList] = None,
        page_num: int = None,
        page_size: int = None,
        total: int = None,
    ):
        # The list of migration progress for each data source.
        self.object_list = object_list
        # The current page number.
        self.page_num = page_num
        # The number of data sources returned on the current page.
        self.page_size = page_size
        # The total number of data sources that meet the query conditions.
        self.total = total

    def validate(self):
        if self.object_list:
            for v1 in self.object_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['objectList'] = []
        if self.object_list is not None:
            for k1 in self.object_list:
                result['objectList'].append(k1.to_map() if k1 else None)

        if self.page_num is not None:
            result['pageNum'] = self.page_num

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.total is not None:
            result['total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.object_list = []
        if m.get('objectList') is not None:
            for k1 in m.get('objectList'):
                temp_model = main_models.GetProgressResponseBodyDataObjectList()
                self.object_list.append(temp_model.from_map(k1))

        if m.get('pageNum') is not None:
            self.page_num = m.get('pageNum')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('total') is not None:
            self.total = m.get('total')

        return self

class GetProgressResponseBodyDataObjectList(DaraModel):
    def __init__(
        self,
        partition_done: int = None,
        partition_todo: int = None,
        size_done: int = None,
        size_todo: int = None,
        source_id: int = None,
        source_name: str = None,
        task_doing: int = None,
        task_done: int = None,
        task_todo: int = None,
    ):
        # The number of migrated partitions.
        self.partition_done = partition_done
        # The number of partitions pending migration.
        self.partition_todo = partition_todo
        # The amount of migrated data, in bytes.
        self.size_done = size_done
        # The amount of data pending migration, in bytes.
        self.size_todo = size_todo
        # The ID of the data source.
        self.source_id = source_id
        # The name of the data source.
        self.source_name = source_name
        # The number of running migration tasks.
        self.task_doing = task_doing
        # The number of completed migration tasks.
        self.task_done = task_done
        # The number of pending or failed migration tasks.
        self.task_todo = task_todo

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.partition_done is not None:
            result['partitionDone'] = self.partition_done

        if self.partition_todo is not None:
            result['partitionTodo'] = self.partition_todo

        if self.size_done is not None:
            result['sizeDone'] = self.size_done

        if self.size_todo is not None:
            result['sizeTodo'] = self.size_todo

        if self.source_id is not None:
            result['sourceId'] = self.source_id

        if self.source_name is not None:
            result['sourceName'] = self.source_name

        if self.task_doing is not None:
            result['taskDoing'] = self.task_doing

        if self.task_done is not None:
            result['taskDone'] = self.task_done

        if self.task_todo is not None:
            result['taskTodo'] = self.task_todo

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('partitionDone') is not None:
            self.partition_done = m.get('partitionDone')

        if m.get('partitionTodo') is not None:
            self.partition_todo = m.get('partitionTodo')

        if m.get('sizeDone') is not None:
            self.size_done = m.get('sizeDone')

        if m.get('sizeTodo') is not None:
            self.size_todo = m.get('sizeTodo')

        if m.get('sourceId') is not None:
            self.source_id = m.get('sourceId')

        if m.get('sourceName') is not None:
            self.source_name = m.get('sourceName')

        if m.get('taskDoing') is not None:
            self.task_doing = m.get('taskDoing')

        if m.get('taskDone') is not None:
            self.task_done = m.get('taskDone')

        if m.get('taskTodo') is not None:
            self.task_todo = m.get('taskTodo')

        return self

