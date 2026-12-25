# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class KnowledgeJobInfoVO(DaraModel):
    def __init__(
        self,
        create_time: str = None,
        creator: str = None,
        description: str = None,
        end_time: str = None,
        job_id: int = None,
        knowledge_cnt: int = None,
        progress: int = None,
        show_job_id: str = None,
        status: str = None,
        supplement: str = None,
        table_cnt: int = None,
    ):
        # The creation time of the task. The format is yyyy-MM-dd HH:mm:ss.
        self.create_time = create_time
        # The creator of the task.
        self.creator = creator
        # The description of the task provided when the task is created.
        self.description = description
        # The end time of the task. The format is yyyy-MM-dd HH:mm:ss.
        self.end_time = end_time
        # The ID of the knowledge inventory task.
        self.job_id = job_id
        # The number of knowledge items inventoried in the task, which is the sum of the counts of all knowledge types.
        self.knowledge_cnt = knowledge_cnt
        # The execution progress of the task, in percentage. It is calculated as the average progress of all subtasks. If there are no subtasks, the value is 0.
        self.progress = progress
        # The task number for display. If the task ID is less than 1000, it is padded to four digits. For example, if the task ID is 1, TASK_0001 is displayed.
        self.show_job_id = show_job_id
        # The status of the knowledge inventory task. Valid values:
        # - INIT: The task is created.
        # - RUNNING: The task is running.
        # - INTERCEPT: The task is interrupted.
        # - FAILED: The task failed.
        # - OVER: The task is terminated.
        # - SUCCESS: The task succeeded.
        self.status = status
        # The supplementary information provided when the task is created.
        self.supplement = supplement
        # The number of tables involved in the task.
        self.table_cnt = table_cnt

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.creator is not None:
            result['Creator'] = self.creator

        if self.description is not None:
            result['Description'] = self.description

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.knowledge_cnt is not None:
            result['KnowledgeCnt'] = self.knowledge_cnt

        if self.progress is not None:
            result['Progress'] = self.progress

        if self.show_job_id is not None:
            result['ShowJobId'] = self.show_job_id

        if self.status is not None:
            result['Status'] = self.status

        if self.supplement is not None:
            result['Supplement'] = self.supplement

        if self.table_cnt is not None:
            result['TableCnt'] = self.table_cnt

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Creator') is not None:
            self.creator = m.get('Creator')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('KnowledgeCnt') is not None:
            self.knowledge_cnt = m.get('KnowledgeCnt')

        if m.get('Progress') is not None:
            self.progress = m.get('Progress')

        if m.get('ShowJobId') is not None:
            self.show_job_id = m.get('ShowJobId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Supplement') is not None:
            self.supplement = m.get('Supplement')

        if m.get('TableCnt') is not None:
            self.table_cnt = m.get('TableCnt')

        return self

