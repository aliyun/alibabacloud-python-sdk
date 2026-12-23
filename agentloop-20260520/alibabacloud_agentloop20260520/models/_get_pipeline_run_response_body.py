# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_agentloop20260520 import models as main_models
from darabonba.model import DaraModel

class GetPipelineRunResponseBody(DaraModel):
    def __init__(
        self,
        agent_space_name: str = None,
        async_nodes: List[main_models.GetPipelineRunResponseBodyAsyncNodes] = None,
        attempt: int = None,
        backfill: main_models.GetPipelineRunResponseBodyBackfill = None,
        backfill_stats: main_models.GetPipelineRunResponseBodyBackfillStats = None,
        error_code: str = None,
        error_message: str = None,
        finish_time: str = None,
        from_time: int = None,
        max_attempts: int = None,
        next_retry_time: str = None,
        node_executions: List[main_models.GetPipelineRunResponseBodyNodeExecutions] = None,
        pipeline_name: str = None,
        pipeline_snapshot: main_models.GetPipelineRunResponseBodyPipelineSnapshot = None,
        request_id: str = None,
        results: Dict[str, Any] = None,
        run_id: str = None,
        start_time: str = None,
        stats: Dict[str, Any] = None,
        status: str = None,
        task_version: int = None,
        to_time: int = None,
        total_count: int = None,
        trigger_time: str = None,
        trigger_type: str = None,
    ):
        # The name of the AgentSpace.
        self.agent_space_name = agent_space_name
        # The list of asynchronous node execution statuses.
        self.async_nodes = async_nodes
        # The current number of retries.
        self.attempt = attempt
        # The frozen configuration for the current backfill.
        self.backfill = backfill
        # The write statistics for the backfill. This applies only to backfills. It indicates the current progress during execution and may be omitted if statistics are not yet available.
        self.backfill_stats = backfill_stats
        # The semantic error code.
        self.error_code = error_code
        # The error message.
        self.error_message = error_message
        # The finish time in ISO 8601 UTC format.
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mm:ss.SSSZ
        self.finish_time = finish_time
        # The start time of the data window in UNIX seconds.
        self.from_time = from_time
        # The maximum number of retries.
        self.max_attempts = max_attempts
        # The next retry time in ISO 8601 UTC format.
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mm:ss.SSSZ
        self.next_retry_time = next_retry_time
        # The list of node execution records.
        self.node_executions = node_executions
        # The name of the pipeline.
        self.pipeline_name = pipeline_name
        # The frozen pipeline configuration snapshot for this run.
        self.pipeline_snapshot = pipeline_snapshot
        # The request ID used to locate the request during troubleshooting.
        self.request_id = request_id
        # The inline run results. This field is returned only when output.inline is set to true during the trigger.
        self.results = results
        # Run Id
        self.run_id = run_id
        # The execution start time in ISO 8601 UTC format.
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mm:ss.SSSZ
        self.start_time = start_time
        # The run statistics, including processedRows (number of processed rows), processedBytes (number of processed bytes), outputRows (number of output rows), outputBytes (number of output bytes), elapsedMs (elapsed time in milliseconds), cpuSec (CPU seconds), cpuCores (number of CPU cores), and tokenCount (number of consumed tokens).
        self.stats = stats
        # The run status. Valid values: Pending, Running, Succeeded, Failed, and Cancelled.
        self.status = status
        # The frozen node version number.
        self.task_version = task_version
        # The end time of the data window in UNIX seconds.
        self.to_time = to_time
        # The total number of input records.
        self.total_count = total_count
        # The trigger time in ISO 8601 UTC format.
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mm:ss.SSSZ
        self.trigger_time = trigger_time
        # The trigger type: Scheduled, Manual, or RunOnce.
        self.trigger_type = trigger_type

    def validate(self):
        if self.async_nodes:
            for v1 in self.async_nodes:
                 if v1:
                    v1.validate()
        if self.backfill:
            self.backfill.validate()
        if self.backfill_stats:
            self.backfill_stats.validate()
        if self.node_executions:
            for v1 in self.node_executions:
                 if v1:
                    v1.validate()
        if self.pipeline_snapshot:
            self.pipeline_snapshot.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_space_name is not None:
            result['agentSpaceName'] = self.agent_space_name

        result['asyncNodes'] = []
        if self.async_nodes is not None:
            for k1 in self.async_nodes:
                result['asyncNodes'].append(k1.to_map() if k1 else None)

        if self.attempt is not None:
            result['attempt'] = self.attempt

        if self.backfill is not None:
            result['backfill'] = self.backfill.to_map()

        if self.backfill_stats is not None:
            result['backfillStats'] = self.backfill_stats.to_map()

        if self.error_code is not None:
            result['errorCode'] = self.error_code

        if self.error_message is not None:
            result['errorMessage'] = self.error_message

        if self.finish_time is not None:
            result['finishTime'] = self.finish_time

        if self.from_time is not None:
            result['fromTime'] = self.from_time

        if self.max_attempts is not None:
            result['maxAttempts'] = self.max_attempts

        if self.next_retry_time is not None:
            result['nextRetryTime'] = self.next_retry_time

        result['nodeExecutions'] = []
        if self.node_executions is not None:
            for k1 in self.node_executions:
                result['nodeExecutions'].append(k1.to_map() if k1 else None)

        if self.pipeline_name is not None:
            result['pipelineName'] = self.pipeline_name

        if self.pipeline_snapshot is not None:
            result['pipelineSnapshot'] = self.pipeline_snapshot.to_map()

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.results is not None:
            result['results'] = self.results

        if self.run_id is not None:
            result['runId'] = self.run_id

        if self.start_time is not None:
            result['startTime'] = self.start_time

        if self.stats is not None:
            result['stats'] = self.stats

        if self.status is not None:
            result['status'] = self.status

        if self.task_version is not None:
            result['taskVersion'] = self.task_version

        if self.to_time is not None:
            result['toTime'] = self.to_time

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        if self.trigger_time is not None:
            result['triggerTime'] = self.trigger_time

        if self.trigger_type is not None:
            result['triggerType'] = self.trigger_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentSpaceName') is not None:
            self.agent_space_name = m.get('agentSpaceName')

        self.async_nodes = []
        if m.get('asyncNodes') is not None:
            for k1 in m.get('asyncNodes'):
                temp_model = main_models.GetPipelineRunResponseBodyAsyncNodes()
                self.async_nodes.append(temp_model.from_map(k1))

        if m.get('attempt') is not None:
            self.attempt = m.get('attempt')

        if m.get('backfill') is not None:
            temp_model = main_models.GetPipelineRunResponseBodyBackfill()
            self.backfill = temp_model.from_map(m.get('backfill'))

        if m.get('backfillStats') is not None:
            temp_model = main_models.GetPipelineRunResponseBodyBackfillStats()
            self.backfill_stats = temp_model.from_map(m.get('backfillStats'))

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMessage') is not None:
            self.error_message = m.get('errorMessage')

        if m.get('finishTime') is not None:
            self.finish_time = m.get('finishTime')

        if m.get('fromTime') is not None:
            self.from_time = m.get('fromTime')

        if m.get('maxAttempts') is not None:
            self.max_attempts = m.get('maxAttempts')

        if m.get('nextRetryTime') is not None:
            self.next_retry_time = m.get('nextRetryTime')

        self.node_executions = []
        if m.get('nodeExecutions') is not None:
            for k1 in m.get('nodeExecutions'):
                temp_model = main_models.GetPipelineRunResponseBodyNodeExecutions()
                self.node_executions.append(temp_model.from_map(k1))

        if m.get('pipelineName') is not None:
            self.pipeline_name = m.get('pipelineName')

        if m.get('pipelineSnapshot') is not None:
            temp_model = main_models.GetPipelineRunResponseBodyPipelineSnapshot()
            self.pipeline_snapshot = temp_model.from_map(m.get('pipelineSnapshot'))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('results') is not None:
            self.results = m.get('results')

        if m.get('runId') is not None:
            self.run_id = m.get('runId')

        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')

        if m.get('stats') is not None:
            self.stats = m.get('stats')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('taskVersion') is not None:
            self.task_version = m.get('taskVersion')

        if m.get('toTime') is not None:
            self.to_time = m.get('toTime')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        if m.get('triggerTime') is not None:
            self.trigger_time = m.get('triggerTime')

        if m.get('triggerType') is not None:
            self.trigger_type = m.get('triggerType')

        return self

class GetPipelineRunResponseBodyPipelineSnapshot(DaraModel):
    def __init__(
        self,
        nodes: List[main_models.GetPipelineRunResponseBodyPipelineSnapshotNodes] = None,
    ):
        # The list of frozen orchestration nodes.
        self.nodes = nodes

    def validate(self):
        if self.nodes:
            for v1 in self.nodes:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['nodes'] = []
        if self.nodes is not None:
            for k1 in self.nodes:
                result['nodes'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.nodes = []
        if m.get('nodes') is not None:
            for k1 in m.get('nodes'):
                temp_model = main_models.GetPipelineRunResponseBodyPipelineSnapshotNodes()
                self.nodes.append(temp_model.from_map(k1))

        return self

class GetPipelineRunResponseBodyPipelineSnapshotNodes(DaraModel):
    def __init__(
        self,
        id: str = None,
        parameters: Dict[str, Any] = None,
        path: str = None,
        type: str = None,
    ):
        # The node ID.
        self.id = id
        # The node parameters in a key-value structure, which vary depending on the node type.
        self.parameters = parameters
        # The node path.
        self.path = path
        # The node type.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['id'] = self.id

        if self.parameters is not None:
            result['parameters'] = self.parameters

        if self.path is not None:
            result['path'] = self.path

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('parameters') is not None:
            self.parameters = m.get('parameters')

        if m.get('path') is not None:
            self.path = m.get('path')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class GetPipelineRunResponseBodyNodeExecutions(DaraModel):
    def __init__(
        self,
        attempt: int = None,
        completion_event_id: str = None,
        error_code: str = None,
        error_message: str = None,
        external_task_id: str = None,
        finished_at_time: str = None,
        input_count: int = None,
        input_ref: main_models.GetPipelineRunResponseBodyNodeExecutionsInputRef = None,
        mode: str = None,
        node_execution_id: str = None,
        node_id: str = None,
        node_type: str = None,
        order: int = None,
        output_count: int = None,
        output_ref: main_models.GetPipelineRunResponseBodyNodeExecutionsOutputRef = None,
        output_start_resource: str = None,
        output_start_seq: int = None,
        run_id: str = None,
        started_at_time: str = None,
        status: str = None,
        task_version: int = None,
    ):
        # The number of execution attempts.
        self.attempt = attempt
        # The completion event identifier.
        self.completion_event_id = completion_event_id
        # The node error code.
        self.error_code = error_code
        # The node error message.
        self.error_message = error_message
        # The external task ID.
        self.external_task_id = external_task_id
        # The node end time.
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mmZ
        self.finished_at_time = finished_at_time
        # The number of input records.
        self.input_count = input_count
        # The node input data reference.
        self.input_ref = input_ref
        # The node execution mode.
        self.mode = mode
        # The node execution ID.
        self.node_execution_id = node_execution_id
        # The node ID.
        self.node_id = node_id
        # The node type.
        self.node_type = node_type
        # The node execution order.
        self.order = order
        # The number of output records.
        self.output_count = output_count
        # The node output data reference.
        self.output_ref = output_ref
        # The output start resource identifier.
        self.output_start_resource = output_start_resource
        # The output start sequence number.
        self.output_start_seq = output_start_seq
        # The run ID.
        self.run_id = run_id
        # The node start time.
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mmZ
        self.started_at_time = started_at_time
        # The node execution status.
        self.status = status
        # The task version number.
        self.task_version = task_version

    def validate(self):
        if self.input_ref:
            self.input_ref.validate()
        if self.output_ref:
            self.output_ref.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attempt is not None:
            result['attempt'] = self.attempt

        if self.completion_event_id is not None:
            result['completionEventId'] = self.completion_event_id

        if self.error_code is not None:
            result['errorCode'] = self.error_code

        if self.error_message is not None:
            result['errorMessage'] = self.error_message

        if self.external_task_id is not None:
            result['externalTaskId'] = self.external_task_id

        if self.finished_at_time is not None:
            result['finishedAtTime'] = self.finished_at_time

        if self.input_count is not None:
            result['inputCount'] = self.input_count

        if self.input_ref is not None:
            result['inputRef'] = self.input_ref.to_map()

        if self.mode is not None:
            result['mode'] = self.mode

        if self.node_execution_id is not None:
            result['nodeExecutionId'] = self.node_execution_id

        if self.node_id is not None:
            result['nodeId'] = self.node_id

        if self.node_type is not None:
            result['nodeType'] = self.node_type

        if self.order is not None:
            result['order'] = self.order

        if self.output_count is not None:
            result['outputCount'] = self.output_count

        if self.output_ref is not None:
            result['outputRef'] = self.output_ref.to_map()

        if self.output_start_resource is not None:
            result['outputStartResource'] = self.output_start_resource

        if self.output_start_seq is not None:
            result['outputStartSeq'] = self.output_start_seq

        if self.run_id is not None:
            result['runId'] = self.run_id

        if self.started_at_time is not None:
            result['startedAtTime'] = self.started_at_time

        if self.status is not None:
            result['status'] = self.status

        if self.task_version is not None:
            result['taskVersion'] = self.task_version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('attempt') is not None:
            self.attempt = m.get('attempt')

        if m.get('completionEventId') is not None:
            self.completion_event_id = m.get('completionEventId')

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMessage') is not None:
            self.error_message = m.get('errorMessage')

        if m.get('externalTaskId') is not None:
            self.external_task_id = m.get('externalTaskId')

        if m.get('finishedAtTime') is not None:
            self.finished_at_time = m.get('finishedAtTime')

        if m.get('inputCount') is not None:
            self.input_count = m.get('inputCount')

        if m.get('inputRef') is not None:
            temp_model = main_models.GetPipelineRunResponseBodyNodeExecutionsInputRef()
            self.input_ref = temp_model.from_map(m.get('inputRef'))

        if m.get('mode') is not None:
            self.mode = m.get('mode')

        if m.get('nodeExecutionId') is not None:
            self.node_execution_id = m.get('nodeExecutionId')

        if m.get('nodeId') is not None:
            self.node_id = m.get('nodeId')

        if m.get('nodeType') is not None:
            self.node_type = m.get('nodeType')

        if m.get('order') is not None:
            self.order = m.get('order')

        if m.get('outputCount') is not None:
            self.output_count = m.get('outputCount')

        if m.get('outputRef') is not None:
            temp_model = main_models.GetPipelineRunResponseBodyNodeExecutionsOutputRef()
            self.output_ref = temp_model.from_map(m.get('outputRef'))

        if m.get('outputStartResource') is not None:
            self.output_start_resource = m.get('outputStartResource')

        if m.get('outputStartSeq') is not None:
            self.output_start_seq = m.get('outputStartSeq')

        if m.get('runId') is not None:
            self.run_id = m.get('runId')

        if m.get('startedAtTime') is not None:
            self.started_at_time = m.get('startedAtTime')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('taskVersion') is not None:
            self.task_version = m.get('taskVersion')

        return self

class GetPipelineRunResponseBodyNodeExecutionsOutputRef(DaraModel):
    def __init__(
        self,
        boundary: str = None,
        digest: str = None,
        kind: str = None,
        owner: str = None,
        resource: str = None,
        schema_version: str = None,
    ):
        # The immutable data boundary identifier.
        self.boundary = boundary
        # The data digest.
        self.digest = digest
        # The reference data type.
        self.kind = kind
        # The data owner identifier.
        self.owner = owner
        # The data resource identifier.
        self.resource = resource
        # The data schema version.
        self.schema_version = schema_version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.boundary is not None:
            result['boundary'] = self.boundary

        if self.digest is not None:
            result['digest'] = self.digest

        if self.kind is not None:
            result['kind'] = self.kind

        if self.owner is not None:
            result['owner'] = self.owner

        if self.resource is not None:
            result['resource'] = self.resource

        if self.schema_version is not None:
            result['schemaVersion'] = self.schema_version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('boundary') is not None:
            self.boundary = m.get('boundary')

        if m.get('digest') is not None:
            self.digest = m.get('digest')

        if m.get('kind') is not None:
            self.kind = m.get('kind')

        if m.get('owner') is not None:
            self.owner = m.get('owner')

        if m.get('resource') is not None:
            self.resource = m.get('resource')

        if m.get('schemaVersion') is not None:
            self.schema_version = m.get('schemaVersion')

        return self

class GetPipelineRunResponseBodyNodeExecutionsInputRef(DaraModel):
    def __init__(
        self,
        boundary: str = None,
        digest: str = None,
        kind: str = None,
        owner: str = None,
        resource: str = None,
        schema_version: str = None,
    ):
        # The immutable data boundary identifier.
        self.boundary = boundary
        # The data digest.
        self.digest = digest
        # The reference data type.
        self.kind = kind
        # The data owner identifier.
        self.owner = owner
        # The data resource identifier.
        self.resource = resource
        # The data schema version.
        self.schema_version = schema_version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.boundary is not None:
            result['boundary'] = self.boundary

        if self.digest is not None:
            result['digest'] = self.digest

        if self.kind is not None:
            result['kind'] = self.kind

        if self.owner is not None:
            result['owner'] = self.owner

        if self.resource is not None:
            result['resource'] = self.resource

        if self.schema_version is not None:
            result['schemaVersion'] = self.schema_version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('boundary') is not None:
            self.boundary = m.get('boundary')

        if m.get('digest') is not None:
            self.digest = m.get('digest')

        if m.get('kind') is not None:
            self.kind = m.get('kind')

        if m.get('owner') is not None:
            self.owner = m.get('owner')

        if m.get('resource') is not None:
            self.resource = m.get('resource')

        if m.get('schemaVersion') is not None:
            self.schema_version = m.get('schemaVersion')

        return self

class GetPipelineRunResponseBodyBackfillStats(DaraModel):
    def __init__(
        self,
        conflicts: int = None,
        inserted: int = None,
        skipped: int = None,
        unconfirmed: int = None,
        updated: int = None,
    ):
        # The number of records that cannot be written due to invalid business keys, multiple row matches during overwrites, or different values for the same key on the same page.
        self.conflicts = conflicts
        # The number of records that are confirmed to be inserted.
        self.inserted = inserted
        # The number of records skipped based on the policy after an existing business key is matched. This includes duplicate inputs with identical content within the same batch.
        self.skipped = skipped
        # The number of records whose write results cannot be confirmed. Verify the destination data first to prevent duplicate writes.
        self.unconfirmed = unconfirmed
        # The number of records that are confirmed to be updated. This value is 0 when the SkipExisting policy is used.
        self.updated = updated

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.conflicts is not None:
            result['conflicts'] = self.conflicts

        if self.inserted is not None:
            result['inserted'] = self.inserted

        if self.skipped is not None:
            result['skipped'] = self.skipped

        if self.unconfirmed is not None:
            result['unconfirmed'] = self.unconfirmed

        if self.updated is not None:
            result['updated'] = self.updated

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('conflicts') is not None:
            self.conflicts = m.get('conflicts')

        if m.get('inserted') is not None:
            self.inserted = m.get('inserted')

        if m.get('skipped') is not None:
            self.skipped = m.get('skipped')

        if m.get('unconfirmed') is not None:
            self.unconfirmed = m.get('unconfirmed')

        if m.get('updated') is not None:
            self.updated = m.get('updated')

        return self

class GetPipelineRunResponseBodyBackfill(DaraModel):
    def __init__(
        self,
        backfill_id: str = None,
        key_columns: List[str] = None,
        on_conflict: str = None,
    ):
        # The UUID v4 confirmed for the current run, which is shared across all windows.
        self.backfill_id = backfill_id
        # The business key columns used to match the source table. At least one column must be selected. Records are considered identical only if the values in all selected columns are exactly the same.
        self.key_columns = key_columns
        # The policy for handling business key conflicts. Valid values: SkipExisting (skips existing records) and UpdateExisting (updates changed writable columns only when the business key uniquely matches). Both policies insert missing records.
        self.on_conflict = on_conflict

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.backfill_id is not None:
            result['backfillId'] = self.backfill_id

        if self.key_columns is not None:
            result['keyColumns'] = self.key_columns

        if self.on_conflict is not None:
            result['onConflict'] = self.on_conflict

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('backfillId') is not None:
            self.backfill_id = m.get('backfillId')

        if m.get('keyColumns') is not None:
            self.key_columns = m.get('keyColumns')

        if m.get('onConflict') is not None:
            self.on_conflict = m.get('onConflict')

        return self

class GetPipelineRunResponseBodyAsyncNodes(DaraModel):
    def __init__(
        self,
        attempt: int = None,
        external_task_id: str = None,
        failed_count: int = None,
        input_tokens: int = None,
        item_ready_count: int = None,
        last_error: str = None,
        node_execution_id: str = None,
        node_id: str = None,
        node_type: str = None,
        output_tokens: int = None,
        record_count: int = None,
        routed: bool = None,
        signal_type: str = None,
        start_attempts: int = None,
        status: str = None,
        task_version: int = None,
        total_tokens: int = None,
    ):
        # The number of execution attempts.
        self.attempt = attempt
        # The external task ID.
        self.external_task_id = external_task_id
        # The number of failed records.
        self.failed_count = failed_count
        # The number of consumed input tokens.
        self.input_tokens = input_tokens
        # The number of ready work items.
        self.item_ready_count = item_ready_count
        # The latest error message.
        self.last_error = last_error
        # The node execution ID.
        self.node_execution_id = node_execution_id
        # The node ID.
        self.node_id = node_id
        # The node type.
        self.node_type = node_type
        # The number of consumed output tokens.
        self.output_tokens = output_tokens
        # The total number of stage records.
        self.record_count = record_count
        # Indicates whether the node has been routed to the downstream stage.
        self.routed = routed
        # The latest signal type.
        self.signal_type = signal_type
        # The number of start attempts.
        self.start_attempts = start_attempts
        # The asynchronous node status.
        self.status = status
        # The task version number.
        self.task_version = task_version
        # The total number of consumed tokens.
        self.total_tokens = total_tokens

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attempt is not None:
            result['attempt'] = self.attempt

        if self.external_task_id is not None:
            result['externalTaskId'] = self.external_task_id

        if self.failed_count is not None:
            result['failedCount'] = self.failed_count

        if self.input_tokens is not None:
            result['inputTokens'] = self.input_tokens

        if self.item_ready_count is not None:
            result['itemReadyCount'] = self.item_ready_count

        if self.last_error is not None:
            result['lastError'] = self.last_error

        if self.node_execution_id is not None:
            result['nodeExecutionId'] = self.node_execution_id

        if self.node_id is not None:
            result['nodeId'] = self.node_id

        if self.node_type is not None:
            result['nodeType'] = self.node_type

        if self.output_tokens is not None:
            result['outputTokens'] = self.output_tokens

        if self.record_count is not None:
            result['recordCount'] = self.record_count

        if self.routed is not None:
            result['routed'] = self.routed

        if self.signal_type is not None:
            result['signalType'] = self.signal_type

        if self.start_attempts is not None:
            result['startAttempts'] = self.start_attempts

        if self.status is not None:
            result['status'] = self.status

        if self.task_version is not None:
            result['taskVersion'] = self.task_version

        if self.total_tokens is not None:
            result['totalTokens'] = self.total_tokens

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('attempt') is not None:
            self.attempt = m.get('attempt')

        if m.get('externalTaskId') is not None:
            self.external_task_id = m.get('externalTaskId')

        if m.get('failedCount') is not None:
            self.failed_count = m.get('failedCount')

        if m.get('inputTokens') is not None:
            self.input_tokens = m.get('inputTokens')

        if m.get('itemReadyCount') is not None:
            self.item_ready_count = m.get('itemReadyCount')

        if m.get('lastError') is not None:
            self.last_error = m.get('lastError')

        if m.get('nodeExecutionId') is not None:
            self.node_execution_id = m.get('nodeExecutionId')

        if m.get('nodeId') is not None:
            self.node_id = m.get('nodeId')

        if m.get('nodeType') is not None:
            self.node_type = m.get('nodeType')

        if m.get('outputTokens') is not None:
            self.output_tokens = m.get('outputTokens')

        if m.get('recordCount') is not None:
            self.record_count = m.get('recordCount')

        if m.get('routed') is not None:
            self.routed = m.get('routed')

        if m.get('signalType') is not None:
            self.signal_type = m.get('signalType')

        if m.get('startAttempts') is not None:
            self.start_attempts = m.get('startAttempts')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('taskVersion') is not None:
            self.task_version = m.get('taskVersion')

        if m.get('totalTokens') is not None:
            self.total_tokens = m.get('totalTokens')

        return self

