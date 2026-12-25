# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class BackFillShrinkRequest(DaraModel):
    def __init__(
        self,
        asc: bool = None,
        back_fill_date: str = None,
        back_fill_date_begin: str = None,
        back_fill_date_end: str = None,
        dag_id: int = None,
        filter_node_ids_shrink: str = None,
        history_dag_id: int = None,
        interval: int = None,
        is_trigger_sub_tree: bool = None,
        start_node_ids_shrink: str = None,
        tid: int = None,
    ):
        # The execution order of the data backfill task flow. Valid values:
        # - **0**: descending order. Runs from the latest date to the earliest date.
        # - **1**: default value. Ascending order. Runs from the earliest date to the latest date.
        self.asc = asc
        # The business time for data backfill. This parameter is required when you backfill data for a specified date.
        self.back_fill_date = back_fill_date
        # The start business time for data backfill. This parameter is required when you backfill data for a specified date range.
        self.back_fill_date_begin = back_fill_date_begin
        # The end business time for data backfill. This parameter is required when you backfill data for a specified date range.
        self.back_fill_date_end = back_fill_date_end
        # The ID of the task flow. You can obtain this parameter by calling the [ListTaskFlow](https://help.aliyun.com/document_detail/424565.html) or [ListLhTaskFlowAndScenario](https://help.aliyun.com/document_detail/426672.html) operation.
        # 
        # This parameter is required.
        self.dag_id = dag_id
        # The filter condition. Specifies the list of node IDs in the task flow that do not require data backfill.
        self.filter_node_ids_shrink = filter_node_ids_shrink
        # The ID of the historical task flow.
        # 
        # > If you do not specify this parameter, the system automatically retrieves the ID of the most recently published task flow version. If no task flow has been published, the system cannot retrieve the task flow version ID, and the call fails.
        self.history_dag_id = history_dag_id
        # The data timestamp interval for data backfill. Unit: hours. Minimum value: 1. Default value: 24.
        self.interval = interval
        # Specifies whether to run downstream nodes. Default value: true.
        self.is_trigger_sub_tree = is_trigger_sub_tree
        # The list of start node IDs for data backfill.
        # 
        # > If this parameter is not specified, the entire task flow is run.
        self.start_node_ids_shrink = start_node_ids_shrink
        # The tenant ID.
        # > You can find the tenant ID by hovering over the profile picture in the upper-right corner of the console. For more information, see [View tenant information](https://help.aliyun.com/document_detail/181330.html).
        self.tid = tid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asc is not None:
            result['Asc'] = self.asc

        if self.back_fill_date is not None:
            result['BackFillDate'] = self.back_fill_date

        if self.back_fill_date_begin is not None:
            result['BackFillDateBegin'] = self.back_fill_date_begin

        if self.back_fill_date_end is not None:
            result['BackFillDateEnd'] = self.back_fill_date_end

        if self.dag_id is not None:
            result['DagId'] = self.dag_id

        if self.filter_node_ids_shrink is not None:
            result['FilterNodeIds'] = self.filter_node_ids_shrink

        if self.history_dag_id is not None:
            result['HistoryDagId'] = self.history_dag_id

        if self.interval is not None:
            result['Interval'] = self.interval

        if self.is_trigger_sub_tree is not None:
            result['IsTriggerSubTree'] = self.is_trigger_sub_tree

        if self.start_node_ids_shrink is not None:
            result['StartNodeIds'] = self.start_node_ids_shrink

        if self.tid is not None:
            result['Tid'] = self.tid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Asc') is not None:
            self.asc = m.get('Asc')

        if m.get('BackFillDate') is not None:
            self.back_fill_date = m.get('BackFillDate')

        if m.get('BackFillDateBegin') is not None:
            self.back_fill_date_begin = m.get('BackFillDateBegin')

        if m.get('BackFillDateEnd') is not None:
            self.back_fill_date_end = m.get('BackFillDateEnd')

        if m.get('DagId') is not None:
            self.dag_id = m.get('DagId')

        if m.get('FilterNodeIds') is not None:
            self.filter_node_ids_shrink = m.get('FilterNodeIds')

        if m.get('HistoryDagId') is not None:
            self.history_dag_id = m.get('HistoryDagId')

        if m.get('Interval') is not None:
            self.interval = m.get('Interval')

        if m.get('IsTriggerSubTree') is not None:
            self.is_trigger_sub_tree = m.get('IsTriggerSubTree')

        if m.get('StartNodeIds') is not None:
            self.start_node_ids_shrink = m.get('StartNodeIds')

        if m.get('Tid') is not None:
            self.tid = m.get('Tid')

        return self

