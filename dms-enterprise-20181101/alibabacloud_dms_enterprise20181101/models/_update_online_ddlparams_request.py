# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateOnlineDDLParamsRequest(DaraModel):
    def __init__(
        self,
        clean_strategy: str = None,
        copy_chunk_mode: str = None,
        copy_chunk_size: str = None,
        cutover_fail_retry_times: str = None,
        cutover_lock_time_seconds: str = None,
        cutover_window_end_time: str = None,
        cutover_window_start_time: str = None,
        job_detail_id: str = None,
        tid: int = None,
    ):
        # The cleanup strategy for the original table after table cutover is completed. Valid values:
        # - DROP: Automatically deletes the invalidated original table.
        # - MOVE: Moves the invalidated original table to the test database for manual cleanup.
        # - NOTHING: Retains the invalidated original table in the original database for manual cleanup.
        self.clean_strategy = clean_strategy
        # The full copy strategy. Valid values:
        # - AUTO: DMS dynamically adjusts the single copy size based on database performance. Do not specify CopyChunkSize at the same time.
        # - RUNNING: Copies data at a specified fixed size. You must specify CopyChunkSize at the same time.
        self.copy_chunk_mode = copy_chunk_mode
        # The number of rows for a single full copy. Pass this parameter as a string of an integer. Valid values: 1 to 60000. Set this parameter only when CopyChunkMode is set to RUNNING, and you must specify this parameter together with CopyChunkMode. A larger number of rows per copy usually shortens the full copy time but has a greater impact on your business.
        self.copy_chunk_size = copy_chunk_size
        # The number of retries when table cutover fails. Pass this parameter as a string of an integer. Valid values: 1 to 30.
        self.cutover_fail_retry_times = cutover_fail_retry_times
        # The lock timeout period during table cutover, in seconds. Pass this parameter as a string of an integer. Valid values: 1 to 30.
        self.cutover_lock_time_seconds = cutover_lock_time_seconds
        # The end time of the table cutover time window, in the HH:mm:ss format. You must specify this parameter together with CutoverWindowStartTime. The end time must be later than the start time by at least 30 minutes. Cross-day windows are not supported.
        self.cutover_window_end_time = cutover_window_end_time
        # The start time of the table cutover time window, in the HH:mm:ss format. You must specify this parameter together with CutoverWindowEndTime. The end time must be later than the start time by at least 30 minutes. Cross-day windows are not supported. After the task meets the cutover conditions, the cutover is performed only within the specified window.
        self.cutover_window_start_time = cutover_window_start_time
        # The task details ID of the lock-free structure change SQL statement. Pass this parameter as a numeric string. You can call ListDBTaskSQLJobDetail to obtain this parameter. This parameter is the same as the JobDetailId in GetOnlineDDLProgress.
        # 
        # This parameter is required.
        self.job_detail_id = job_detail_id
        # The DMS tenant ID. You can view the tenant information by clicking the avatar in the upper-right corner of the DMS console. If this parameter is not specified, the default tenant to which the current caller belongs is used.
        self.tid = tid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.clean_strategy is not None:
            result['CleanStrategy'] = self.clean_strategy

        if self.copy_chunk_mode is not None:
            result['CopyChunkMode'] = self.copy_chunk_mode

        if self.copy_chunk_size is not None:
            result['CopyChunkSize'] = self.copy_chunk_size

        if self.cutover_fail_retry_times is not None:
            result['CutoverFailRetryTimes'] = self.cutover_fail_retry_times

        if self.cutover_lock_time_seconds is not None:
            result['CutoverLockTimeSeconds'] = self.cutover_lock_time_seconds

        if self.cutover_window_end_time is not None:
            result['CutoverWindowEndTime'] = self.cutover_window_end_time

        if self.cutover_window_start_time is not None:
            result['CutoverWindowStartTime'] = self.cutover_window_start_time

        if self.job_detail_id is not None:
            result['JobDetailId'] = self.job_detail_id

        if self.tid is not None:
            result['Tid'] = self.tid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CleanStrategy') is not None:
            self.clean_strategy = m.get('CleanStrategy')

        if m.get('CopyChunkMode') is not None:
            self.copy_chunk_mode = m.get('CopyChunkMode')

        if m.get('CopyChunkSize') is not None:
            self.copy_chunk_size = m.get('CopyChunkSize')

        if m.get('CutoverFailRetryTimes') is not None:
            self.cutover_fail_retry_times = m.get('CutoverFailRetryTimes')

        if m.get('CutoverLockTimeSeconds') is not None:
            self.cutover_lock_time_seconds = m.get('CutoverLockTimeSeconds')

        if m.get('CutoverWindowEndTime') is not None:
            self.cutover_window_end_time = m.get('CutoverWindowEndTime')

        if m.get('CutoverWindowStartTime') is not None:
            self.cutover_window_start_time = m.get('CutoverWindowStartTime')

        if m.get('JobDetailId') is not None:
            self.job_detail_id = m.get('JobDetailId')

        if m.get('Tid') is not None:
            self.tid = m.get('Tid')

        return self

