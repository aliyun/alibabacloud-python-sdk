# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_agentloop20260520 import models as main_models
from darabonba.model import DaraModel

class ListPipelinesResponseBody(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        pipelines: List[main_models.ListPipelinesResponseBodyPipelines] = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The maximum number of entries per page passed in the request. This value is echoed back.
        self.max_results = max_results
        # The token for the next page. An empty string indicates that the last page is reached.
        self.next_token = next_token
        # The list of pipelines.
        self.pipelines = pipelines
        # The request ID, which is used to locate the request when troubleshooting issues.
        self.request_id = request_id
        # The total number of pipelines that meet the filter conditions.
        self.total_count = total_count

    def validate(self):
        if self.pipelines:
            for v1 in self.pipelines:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        result['pipelines'] = []
        if self.pipelines is not None:
            for k1 in self.pipelines:
                result['pipelines'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        self.pipelines = []
        if m.get('pipelines') is not None:
            for k1 in m.get('pipelines'):
                temp_model = main_models.ListPipelinesResponseBodyPipelines()
                self.pipelines.append(temp_model.from_map(k1))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class ListPipelinesResponseBodyPipelines(DaraModel):
    def __init__(
        self,
        committed_watermark: int = None,
        create_time: str = None,
        description: str = None,
        execute_policy: main_models.ListPipelinesResponseBodyPipelinesExecutePolicy = None,
        last_run_id: str = None,
        last_run_status: str = None,
        next_trigger_time: int = None,
        paused_reason: str = None,
        pipeline: main_models.ListPipelinesResponseBodyPipelinesPipeline = None,
        pipeline_kind: str = None,
        pipeline_name: str = None,
        region_id: str = None,
        schedule_status: str = None,
        schedule_type: str = None,
        sink: main_models.ListPipelinesResponseBodyPipelinesSink = None,
        source: main_models.ListPipelinesResponseBodyPipelinesSource = None,
        update_time: str = None,
        version: int = None,
        workspace: str = None,
    ):
        # The timestamp of the committed watermark.
        self.committed_watermark = committed_watermark
        # The time when the pipeline was created. The time is in the ISO 8601 standard in UTC.
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mm:ssZ
        self.create_time = create_time
        # The description of the pipeline.
        self.description = description
        # The execution policy.
        self.execute_policy = execute_policy
        # The ID of the last run.
        self.last_run_id = last_run_id
        # The status of the last run.
        self.last_run_status = last_run_status
        # The timestamp of the next scheduled trigger.
        self.next_trigger_time = next_trigger_time
        # The reason for the schedule pause.
        self.paused_reason = paused_reason
        # The orchestration configuration of the pipeline.
        self.pipeline = pipeline
        # The type of the pipeline.
        self.pipeline_kind = pipeline_kind
        # The name of the pipeline.
        self.pipeline_name = pipeline_name
        # The region ID.
        self.region_id = region_id
        # The schedule status. Valid values: None for no scheduling in RunOnce pipelines, Active, Paused, and Terminated.
        self.schedule_status = schedule_status
        # The schedule type. Valid values: RunOnce for one-time execution, and Scheduled for periodic scheduling.
        self.schedule_type = schedule_type
        # The pipeline sink, which is the destination for data writing.
        self.sink = sink
        # The data source of the pipeline.
        self.source = source
        # The time when the pipeline was last updated. The time is in the ISO 8601 standard in UTC.
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mm:ssZ
        self.update_time = update_time
        # The version number of the pipeline configuration.
        self.version = version
        # The workspace associated with the pipeline.
        self.workspace = workspace

    def validate(self):
        if self.execute_policy:
            self.execute_policy.validate()
        if self.pipeline:
            self.pipeline.validate()
        if self.sink:
            self.sink.validate()
        if self.source:
            self.source.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.committed_watermark is not None:
            result['committedWatermark'] = self.committed_watermark

        if self.create_time is not None:
            result['createTime'] = self.create_time

        if self.description is not None:
            result['description'] = self.description

        if self.execute_policy is not None:
            result['executePolicy'] = self.execute_policy.to_map()

        if self.last_run_id is not None:
            result['lastRunId'] = self.last_run_id

        if self.last_run_status is not None:
            result['lastRunStatus'] = self.last_run_status

        if self.next_trigger_time is not None:
            result['nextTriggerTime'] = self.next_trigger_time

        if self.paused_reason is not None:
            result['pausedReason'] = self.paused_reason

        if self.pipeline is not None:
            result['pipeline'] = self.pipeline.to_map()

        if self.pipeline_kind is not None:
            result['pipelineKind'] = self.pipeline_kind

        if self.pipeline_name is not None:
            result['pipelineName'] = self.pipeline_name

        if self.region_id is not None:
            result['regionId'] = self.region_id

        if self.schedule_status is not None:
            result['scheduleStatus'] = self.schedule_status

        if self.schedule_type is not None:
            result['scheduleType'] = self.schedule_type

        if self.sink is not None:
            result['sink'] = self.sink.to_map()

        if self.source is not None:
            result['source'] = self.source.to_map()

        if self.update_time is not None:
            result['updateTime'] = self.update_time

        if self.version is not None:
            result['version'] = self.version

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('committedWatermark') is not None:
            self.committed_watermark = m.get('committedWatermark')

        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('executePolicy') is not None:
            temp_model = main_models.ListPipelinesResponseBodyPipelinesExecutePolicy()
            self.execute_policy = temp_model.from_map(m.get('executePolicy'))

        if m.get('lastRunId') is not None:
            self.last_run_id = m.get('lastRunId')

        if m.get('lastRunStatus') is not None:
            self.last_run_status = m.get('lastRunStatus')

        if m.get('nextTriggerTime') is not None:
            self.next_trigger_time = m.get('nextTriggerTime')

        if m.get('pausedReason') is not None:
            self.paused_reason = m.get('pausedReason')

        if m.get('pipeline') is not None:
            temp_model = main_models.ListPipelinesResponseBodyPipelinesPipeline()
            self.pipeline = temp_model.from_map(m.get('pipeline'))

        if m.get('pipelineKind') is not None:
            self.pipeline_kind = m.get('pipelineKind')

        if m.get('pipelineName') is not None:
            self.pipeline_name = m.get('pipelineName')

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        if m.get('scheduleStatus') is not None:
            self.schedule_status = m.get('scheduleStatus')

        if m.get('scheduleType') is not None:
            self.schedule_type = m.get('scheduleType')

        if m.get('sink') is not None:
            temp_model = main_models.ListPipelinesResponseBodyPipelinesSink()
            self.sink = temp_model.from_map(m.get('sink'))

        if m.get('source') is not None:
            temp_model = main_models.ListPipelinesResponseBodyPipelinesSource()
            self.source = temp_model.from_map(m.get('source'))

        if m.get('updateTime') is not None:
            self.update_time = m.get('updateTime')

        if m.get('version') is not None:
            self.version = m.get('version')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

class ListPipelinesResponseBodyPipelinesSource(DaraModel):
    def __init__(
        self,
        dataset: main_models.ListPipelinesResponseBodyPipelinesSourceDataset = None,
        input_fields: List[main_models.ListPipelinesResponseBodyPipelinesSourceInputFields] = None,
        logstore: main_models.ListPipelinesResponseBodyPipelinesSourceLogstore = None,
        oss: main_models.PipelineOssSource = None,
        trajectory: main_models.ListPipelinesResponseBodyPipelinesSourceTrajectory = None,
        type: str = None,
    ):
        # The Dataset datasource config under the current AgentSpace.
        self.dataset = dataset
        # The input fields and their types. For OSS sources, the fields are derived from the file structure.
        self.input_fields = input_fields
        # The SLS Logstore datasource config.
        self.logstore = logstore
        # When source.type is set to oss, source.oss echoes format, region, roleArn, and uri. The initial version does not have available formatOptions configuration keys, and empty configurations do not appear in the response.
        self.oss = oss
        # The trajectory data configuration. This parameter is optional and takes effect only when the type is trace. It retrieves ATIF standard trajectory data from the trajectory cleaning service and extends the data by feature.
        self.trajectory = trajectory
        # The type of the data source. Valid values: logstore, dataset, trace, and oss. The trace value indicates a trace signal-driven processing mode. The validity of the enumerated values is verified by the server.
        self.type = type

    def validate(self):
        if self.dataset:
            self.dataset.validate()
        if self.input_fields:
            for v1 in self.input_fields:
                 if v1:
                    v1.validate()
        if self.logstore:
            self.logstore.validate()
        if self.oss:
            self.oss.validate()
        if self.trajectory:
            self.trajectory.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dataset is not None:
            result['dataset'] = self.dataset.to_map()

        result['inputFields'] = []
        if self.input_fields is not None:
            for k1 in self.input_fields:
                result['inputFields'].append(k1.to_map() if k1 else None)

        if self.logstore is not None:
            result['logstore'] = self.logstore.to_map()

        if self.oss is not None:
            result['oss'] = self.oss.to_map()

        if self.trajectory is not None:
            result['trajectory'] = self.trajectory.to_map()

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('dataset') is not None:
            temp_model = main_models.ListPipelinesResponseBodyPipelinesSourceDataset()
            self.dataset = temp_model.from_map(m.get('dataset'))

        self.input_fields = []
        if m.get('inputFields') is not None:
            for k1 in m.get('inputFields'):
                temp_model = main_models.ListPipelinesResponseBodyPipelinesSourceInputFields()
                self.input_fields.append(temp_model.from_map(k1))

        if m.get('logstore') is not None:
            temp_model = main_models.ListPipelinesResponseBodyPipelinesSourceLogstore()
            self.logstore = temp_model.from_map(m.get('logstore'))

        if m.get('oss') is not None:
            temp_model = main_models.PipelineOssSource()
            self.oss = temp_model.from_map(m.get('oss'))

        if m.get('trajectory') is not None:
            temp_model = main_models.ListPipelinesResponseBodyPipelinesSourceTrajectory()
            self.trajectory = temp_model.from_map(m.get('trajectory'))

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class ListPipelinesResponseBodyPipelinesSourceTrajectory(DaraModel):
    def __init__(
        self,
        enrich: main_models.ListPipelinesResponseBodyPipelinesSourceTrajectoryEnrich = None,
    ):
        # The trajectory enrichment configuration. It mounts trajectory data into the cleaning result by trace_id. When writing to the dataset, the data is stored in the fixed column agent_trajectory, and the column value is the trajectory JSON content.
        self.enrich = enrich

    def validate(self):
        if self.enrich:
            self.enrich.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enrich is not None:
            result['enrich'] = self.enrich.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('enrich') is not None:
            temp_model = main_models.ListPipelinesResponseBodyPipelinesSourceTrajectoryEnrich()
            self.enrich = temp_model.from_map(m.get('enrich'))

        return self

class ListPipelinesResponseBodyPipelinesSourceTrajectoryEnrich(DaraModel):
    def __init__(
        self,
        columns: List[str] = None,
        enabled: bool = None,
    ):
        # The list of enrichment columns. This parameter is retained for compatibility. The current implementation outputs a single fixed column named agent_trajectory, and this parameter no longer affects the output.
        self.columns = columns
        # Specifies whether to enable trajectory enrichment.
        self.enabled = enabled

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.columns is not None:
            result['columns'] = self.columns

        if self.enabled is not None:
            result['enabled'] = self.enabled

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('columns') is not None:
            self.columns = m.get('columns')

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        return self

class ListPipelinesResponseBodyPipelinesSourceLogstore(DaraModel):
    def __init__(
        self,
        logstore: str = None,
        project: str = None,
        query: str = None,
    ):
        # The name of the SLS Logstore.
        self.logstore = logstore
        # The name of the SLS project.
        self.project = project
        # The filtered query statement, which uses the SLS query and analysis syntax.
        self.query = query

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.logstore is not None:
            result['logstore'] = self.logstore

        if self.project is not None:
            result['project'] = self.project

        if self.query is not None:
            result['query'] = self.query

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('logstore') is not None:
            self.logstore = m.get('logstore')

        if m.get('project') is not None:
            self.project = m.get('project')

        if m.get('query') is not None:
            self.query = m.get('query')

        return self

class ListPipelinesResponseBodyPipelinesSourceInputFields(DaraModel):
    def __init__(
        self,
        name: str = None,
        type: str = None,
    ):
        # The name of the field.
        self.name = name
        # The type of the field. Valid values: text, long, double, and json.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['name'] = self.name

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class ListPipelinesResponseBodyPipelinesSourceDataset(DaraModel):
    def __init__(
        self,
        dataset: str = None,
        filter: str = None,
        version: str = None,
    ):
        # The name of the source dataset.
        self.dataset = dataset
        # The data filtering conditions for the dataset.
        self.filter = filter
        # The version of the source dataset.
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dataset is not None:
            result['dataset'] = self.dataset

        if self.filter is not None:
            result['filter'] = self.filter

        if self.version is not None:
            result['version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('dataset') is not None:
            self.dataset = m.get('dataset')

        if m.get('filter') is not None:
            self.filter = m.get('filter')

        if m.get('version') is not None:
            self.version = m.get('version')

        return self

class ListPipelinesResponseBodyPipelinesSink(DaraModel):
    def __init__(
        self,
        condition: main_models.ListPipelinesResponseBodyPipelinesSinkCondition = None,
        dataset: main_models.ListPipelinesResponseBodyPipelinesSinkDataset = None,
        type: str = None,
    ):
        # The conditional routing configuration. This parameter is used only when the sink type is condition.
        self.condition = condition
        # The destination dataset configuration for the dataset sink. This parameter is used only when the sink type is dataset.
        self.dataset = dataset
        # The sink type. Valid values: dataset and condition.
        self.type = type

    def validate(self):
        if self.condition:
            self.condition.validate()
        if self.dataset:
            self.dataset.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.condition is not None:
            result['condition'] = self.condition.to_map()

        if self.dataset is not None:
            result['dataset'] = self.dataset.to_map()

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('condition') is not None:
            temp_model = main_models.ListPipelinesResponseBodyPipelinesSinkCondition()
            self.condition = temp_model.from_map(m.get('condition'))

        if m.get('dataset') is not None:
            temp_model = main_models.ListPipelinesResponseBodyPipelinesSinkDataset()
            self.dataset = temp_model.from_map(m.get('dataset'))

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class ListPipelinesResponseBodyPipelinesSinkDataset(DaraModel):
    def __init__(
        self,
        agent_space: str = None,
        dataset: str = None,
    ):
        # The name of the AgentSpace to which the destination dataset belongs.
        self.agent_space = agent_space
        # The name of the destination dataset.
        self.dataset = dataset

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_space is not None:
            result['agentSpace'] = self.agent_space

        if self.dataset is not None:
            result['dataset'] = self.dataset

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentSpace') is not None:
            self.agent_space = m.get('agentSpace')

        if m.get('dataset') is not None:
            self.dataset = m.get('dataset')

        return self

class ListPipelinesResponseBodyPipelinesSinkCondition(DaraModel):
    def __init__(
        self,
        default_sink: main_models.ListPipelinesResponseBodyPipelinesSinkConditionDefaultSink = None,
        match_mode: str = None,
        routes: List[main_models.ListPipelinesResponseBodyPipelinesSinkConditionRoutes] = None,
    ):
        # The default sink used when no conditional route is matched.
        self.default_sink = default_sink
        # The route matching mode. Currently, only all is supported.
        self.match_mode = match_mode
        # The list of conditional routes.
        self.routes = routes

    def validate(self):
        if self.default_sink:
            self.default_sink.validate()
        if self.routes:
            for v1 in self.routes:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.default_sink is not None:
            result['defaultSink'] = self.default_sink.to_map()

        if self.match_mode is not None:
            result['matchMode'] = self.match_mode

        result['routes'] = []
        if self.routes is not None:
            for k1 in self.routes:
                result['routes'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('defaultSink') is not None:
            temp_model = main_models.ListPipelinesResponseBodyPipelinesSinkConditionDefaultSink()
            self.default_sink = temp_model.from_map(m.get('defaultSink'))

        if m.get('matchMode') is not None:
            self.match_mode = m.get('matchMode')

        self.routes = []
        if m.get('routes') is not None:
            for k1 in m.get('routes'):
                temp_model = main_models.ListPipelinesResponseBodyPipelinesSinkConditionRoutes()
                self.routes.append(temp_model.from_map(k1))

        return self

class ListPipelinesResponseBodyPipelinesSinkConditionRoutes(DaraModel):
    def __init__(
        self,
        expression: str = None,
        id: str = None,
        sink: main_models.ListPipelinesResponseBodyPipelinesSinkConditionRoutesSink = None,
    ):
        # The route expression in Search Processing Language (SPL). Only where, project, and extend are supported.
        self.expression = expression
        # The route ID.
        self.id = id
        # The sink for the route.
        self.sink = sink

    def validate(self):
        if self.sink:
            self.sink.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.expression is not None:
            result['expression'] = self.expression

        if self.id is not None:
            result['id'] = self.id

        if self.sink is not None:
            result['sink'] = self.sink.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('expression') is not None:
            self.expression = m.get('expression')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('sink') is not None:
            temp_model = main_models.ListPipelinesResponseBodyPipelinesSinkConditionRoutesSink()
            self.sink = temp_model.from_map(m.get('sink'))

        return self

class ListPipelinesResponseBodyPipelinesSinkConditionRoutesSink(DaraModel):
    def __init__(
        self,
        dataset: main_models.ListPipelinesResponseBodyPipelinesSinkConditionRoutesSinkDataset = None,
        type: str = None,
    ):
        # The destination dataset for the route.
        self.dataset = dataset
        # The sink type for the route. Currently, only dataset is supported.
        self.type = type

    def validate(self):
        if self.dataset:
            self.dataset.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dataset is not None:
            result['dataset'] = self.dataset.to_map()

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('dataset') is not None:
            temp_model = main_models.ListPipelinesResponseBodyPipelinesSinkConditionRoutesSinkDataset()
            self.dataset = temp_model.from_map(m.get('dataset'))

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class ListPipelinesResponseBodyPipelinesSinkConditionRoutesSinkDataset(DaraModel):
    def __init__(
        self,
        agent_space: str = None,
        dataset: str = None,
    ):
        # The name of the AgentSpace to which the destination dataset belongs.
        self.agent_space = agent_space
        # The name of the destination dataset.
        self.dataset = dataset

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_space is not None:
            result['agentSpace'] = self.agent_space

        if self.dataset is not None:
            result['dataset'] = self.dataset

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentSpace') is not None:
            self.agent_space = m.get('agentSpace')

        if m.get('dataset') is not None:
            self.dataset = m.get('dataset')

        return self

class ListPipelinesResponseBodyPipelinesSinkConditionDefaultSink(DaraModel):
    def __init__(
        self,
        dataset: main_models.ListPipelinesResponseBodyPipelinesSinkConditionDefaultSinkDataset = None,
        type: str = None,
    ):
        # The default destination dataset.
        self.dataset = dataset
        # The default sink type. Currently, only dataset is supported.
        self.type = type

    def validate(self):
        if self.dataset:
            self.dataset.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dataset is not None:
            result['dataset'] = self.dataset.to_map()

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('dataset') is not None:
            temp_model = main_models.ListPipelinesResponseBodyPipelinesSinkConditionDefaultSinkDataset()
            self.dataset = temp_model.from_map(m.get('dataset'))

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class ListPipelinesResponseBodyPipelinesSinkConditionDefaultSinkDataset(DaraModel):
    def __init__(
        self,
        agent_space: str = None,
        dataset: str = None,
    ):
        # The name of the AgentSpace to which the default destination dataset belongs.
        self.agent_space = agent_space
        # The name of the default destination dataset.
        self.dataset = dataset

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_space is not None:
            result['agentSpace'] = self.agent_space

        if self.dataset is not None:
            result['dataset'] = self.dataset

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentSpace') is not None:
            self.agent_space = m.get('agentSpace')

        if m.get('dataset') is not None:
            self.dataset = m.get('dataset')

        return self

class ListPipelinesResponseBodyPipelinesPipeline(DaraModel):
    def __init__(
        self,
        nodes: List[main_models.ListPipelinesResponseBodyPipelinesPipelineNodes] = None,
    ):
        # The list of orchestration nodes.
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
                temp_model = main_models.ListPipelinesResponseBodyPipelinesPipelineNodes()
                self.nodes.append(temp_model.from_map(k1))

        return self

class ListPipelinesResponseBodyPipelinesPipelineNodes(DaraModel):
    def __init__(
        self,
        id: str = None,
        parameters: Dict[str, Any] = None,
        type: str = None,
    ):
        # The node ID.
        self.id = id
        # The node parameters. The parameters use a key-value structure and vary based on the node type.
        self.parameters = parameters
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

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('parameters') is not None:
            self.parameters = m.get('parameters')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class ListPipelinesResponseBodyPipelinesExecutePolicy(DaraModel):
    def __init__(
        self,
        continuous: main_models.ListPipelinesResponseBodyPipelinesExecutePolicyContinuous = None,
        mode: str = None,
        run_once: main_models.ListPipelinesResponseBodyPipelinesExecutePolicyRunOnce = None,
        scheduled: main_models.ListPipelinesResponseBodyPipelinesExecutePolicyScheduled = None,
    ):
        # The continuous execution configuration. This configuration is used when type is set to trace. The processing frequency is a fixed value managed by the server.
        self.continuous = continuous
        # The scheduling mode. RunOnce indicates one-time execution, and Scheduled indicates periodic scheduling.
        self.mode = mode
        # The parameters for one-time execution. This parameter has a value only when mode is set to RunOnce.
        self.run_once = run_once
        # The parameters for periodic scheduling. This parameter has a value only when mode is set to Scheduled.
        self.scheduled = scheduled

    def validate(self):
        if self.continuous:
            self.continuous.validate()
        if self.run_once:
            self.run_once.validate()
        if self.scheduled:
            self.scheduled.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.continuous is not None:
            result['continuous'] = self.continuous.to_map()

        if self.mode is not None:
            result['mode'] = self.mode

        if self.run_once is not None:
            result['runOnce'] = self.run_once.to_map()

        if self.scheduled is not None:
            result['scheduled'] = self.scheduled.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('continuous') is not None:
            temp_model = main_models.ListPipelinesResponseBodyPipelinesExecutePolicyContinuous()
            self.continuous = temp_model.from_map(m.get('continuous'))

        if m.get('mode') is not None:
            self.mode = m.get('mode')

        if m.get('runOnce') is not None:
            temp_model = main_models.ListPipelinesResponseBodyPipelinesExecutePolicyRunOnce()
            self.run_once = temp_model.from_map(m.get('runOnce'))

        if m.get('scheduled') is not None:
            temp_model = main_models.ListPipelinesResponseBodyPipelinesExecutePolicyScheduled()
            self.scheduled = temp_model.from_map(m.get('scheduled'))

        return self

class ListPipelinesResponseBodyPipelinesExecutePolicyScheduled(DaraModel):
    def __init__(
        self,
        data_window: str = None,
        from_time: int = None,
        interval: str = None,
    ):
        # The data timestamp range each time you execute. The format is [start,end), which includes the start time but excludes the end time. The calculation is based on the scheduled time to execute from left to right. ±integer s/m/h/d indicates an offset, @s/m/h/d indicates rounding down, and 0s indicates the base time. The time is calculated in the UTC+8 time zone. For example, [-1d@d+12h,-1d@d+18h) indicates 12:00 to 18:00 on the previous day. This parameter applies only to Logstore time query epoch nodes. It cannot be enabled at the same time as border extension, and the end time cannot be later than the time to execute.
        self.data_window = data_window
        # The start time of the scheduling. The value is a UNIX timestamp in milliseconds.
        self.from_time = from_time
        # The scheduling interval, such as 1h or 30m.
        self.interval = interval

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data_window is not None:
            result['dataWindow'] = self.data_window

        if self.from_time is not None:
            result['fromTime'] = self.from_time

        if self.interval is not None:
            result['interval'] = self.interval

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('dataWindow') is not None:
            self.data_window = m.get('dataWindow')

        if m.get('fromTime') is not None:
            self.from_time = m.get('fromTime')

        if m.get('interval') is not None:
            self.interval = m.get('interval')

        return self

class ListPipelinesResponseBodyPipelinesExecutePolicyRunOnce(DaraModel):
    def __init__(
        self,
        from_time: int = None,
        to_time: int = None,
    ):
        # The start time of the time slice. The value is a UNIX timestamp in milliseconds.
        self.from_time = from_time
        # The end time of the time slice. The value is a UNIX timestamp in milliseconds.
        self.to_time = to_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.from_time is not None:
            result['fromTime'] = self.from_time

        if self.to_time is not None:
            result['toTime'] = self.to_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fromTime') is not None:
            self.from_time = m.get('fromTime')

        if m.get('toTime') is not None:
            self.to_time = m.get('toTime')

        return self

class ListPipelinesResponseBodyPipelinesExecutePolicyContinuous(DaraModel):
    def __init__(
        self,
        from_time: int = None,
    ):
        # The bootstrap start time. The value is a UNIX timestamp in seconds, which has the same precision as runOnce/scheduled.fromTime. Millisecond values greater than or equal to 1e12 are automatically converted. The cursor starts from this time aligned to the grid and catches up window by window. After catching up, it switches to minute intervals. By default, it starts from the current time and processes only incremental data.
        self.from_time = from_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.from_time is not None:
            result['fromTime'] = self.from_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fromTime') is not None:
            self.from_time = m.get('fromTime')

        return self

