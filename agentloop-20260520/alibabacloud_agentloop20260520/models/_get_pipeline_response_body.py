# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_agentloop20260520 import models as main_models
from darabonba.model import DaraModel

class GetPipelineResponseBody(DaraModel):
    def __init__(
        self,
        committed_watermark: int = None,
        create_time: str = None,
        description: str = None,
        execute_policy: main_models.GetPipelineResponseBodyExecutePolicy = None,
        last_run_id: str = None,
        last_run_status: str = None,
        next_trigger_time: int = None,
        pipeline: main_models.GetPipelineResponseBodyPipeline = None,
        pipeline_kind: str = None,
        pipeline_name: str = None,
        region_id: str = None,
        request_id: str = None,
        schedule_status: str = None,
        schedule_type: str = None,
        sink: main_models.GetPipelineResponseBodySink = None,
        source: main_models.GetPipelineResponseBodySource = None,
        update_time: str = None,
        version: int = None,
        workspace: str = None,
    ):
        # The committed watermark. The value is a UNIX timestamp in seconds.
        self.committed_watermark = committed_watermark
        # The time when the pipeline was created, in ISO 8601 UTC format.
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mm:ssZ
        self.create_time = create_time
        # The pipeline description.
        self.description = description
        # The execution policy.
        self.execute_policy = execute_policy
        # The ID of the last run.
        self.last_run_id = last_run_id
        # The status of the last run.
        self.last_run_status = last_run_status
        # The next schedule trigger time. The value is a UNIX timestamp in seconds.
        self.next_trigger_time = next_trigger_time
        # The pipeline configuration, including node orchestration.
        self.pipeline = pipeline
        # The pipeline type.
        self.pipeline_kind = pipeline_kind
        # The pipeline name.
        self.pipeline_name = pipeline_name
        # The ID of the region where the pipeline is located.
        self.region_id = region_id
        # The request ID, which is used to locate the request when troubleshooting issues.
        self.request_id = request_id
        # The schedule status. Valid values: None, Active, Paused, and Terminated.
        self.schedule_status = schedule_status
        # The schedule type. Valid values: RunOnce, Scheduled, and Continuous. Continuous indicates continuous execution driven by trace source signals.
        self.schedule_type = schedule_type
        # The pipeline sink, which specifies the destination for writing data.
        self.sink = sink
        # The data source of the pipeline.
        self.source = source
        # The time when the pipeline was last updated, in ISO 8601 UTC format.
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mm:ssZ
        self.update_time = update_time
        # The version of the pipeline configuration.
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

        if self.pipeline is not None:
            result['pipeline'] = self.pipeline.to_map()

        if self.pipeline_kind is not None:
            result['pipelineKind'] = self.pipeline_kind

        if self.pipeline_name is not None:
            result['pipelineName'] = self.pipeline_name

        if self.region_id is not None:
            result['regionId'] = self.region_id

        if self.request_id is not None:
            result['requestId'] = self.request_id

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
            temp_model = main_models.GetPipelineResponseBodyExecutePolicy()
            self.execute_policy = temp_model.from_map(m.get('executePolicy'))

        if m.get('lastRunId') is not None:
            self.last_run_id = m.get('lastRunId')

        if m.get('lastRunStatus') is not None:
            self.last_run_status = m.get('lastRunStatus')

        if m.get('nextTriggerTime') is not None:
            self.next_trigger_time = m.get('nextTriggerTime')

        if m.get('pipeline') is not None:
            temp_model = main_models.GetPipelineResponseBodyPipeline()
            self.pipeline = temp_model.from_map(m.get('pipeline'))

        if m.get('pipelineKind') is not None:
            self.pipeline_kind = m.get('pipelineKind')

        if m.get('pipelineName') is not None:
            self.pipeline_name = m.get('pipelineName')

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('scheduleStatus') is not None:
            self.schedule_status = m.get('scheduleStatus')

        if m.get('scheduleType') is not None:
            self.schedule_type = m.get('scheduleType')

        if m.get('sink') is not None:
            temp_model = main_models.GetPipelineResponseBodySink()
            self.sink = temp_model.from_map(m.get('sink'))

        if m.get('source') is not None:
            temp_model = main_models.GetPipelineResponseBodySource()
            self.source = temp_model.from_map(m.get('source'))

        if m.get('updateTime') is not None:
            self.update_time = m.get('updateTime')

        if m.get('version') is not None:
            self.version = m.get('version')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

class GetPipelineResponseBodySource(DaraModel):
    def __init__(
        self,
        dataset: main_models.GetPipelineResponseBodySourceDataset = None,
        input_fields: List[main_models.GetPipelineResponseBodySourceInputFields] = None,
        logstore: main_models.GetPipelineResponseBodySourceLogstore = None,
        oss: main_models.PipelineOssSource = None,
        trajectory: main_models.GetPipelineResponseBodySourceTrajectory = None,
        type: str = None,
    ):
        # The Dataset datasource config under the current AgentSpace.
        self.dataset = dataset
        # The input fields and their data types. For OSS sources, the fields are inferred based on the file structure.
        self.input_fields = input_fields
        # The Simple Log Service (SLS) Logstore datasource config.
        self.logstore = logstore
        # When source.type is set to oss, source.oss returns format, region, roleArn, and uri. In the initial version, no formatOptions configuration keys are available, and empty configurations are not included in the response.
        self.oss = oss
        # The trajectory data configuration. This parameter is optional and takes effect only when the type is set to trace. It obtains ATIF standard trajectory data from the trajectory cleaning service and extends it based on features.
        self.trajectory = trajectory
        # The data source type. Valid values: logstore, dataset, trace, and oss. The trace value indicates the trace signal-driven processing mode. The validity of the enumerated values is verified by the server.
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
            temp_model = main_models.GetPipelineResponseBodySourceDataset()
            self.dataset = temp_model.from_map(m.get('dataset'))

        self.input_fields = []
        if m.get('inputFields') is not None:
            for k1 in m.get('inputFields'):
                temp_model = main_models.GetPipelineResponseBodySourceInputFields()
                self.input_fields.append(temp_model.from_map(k1))

        if m.get('logstore') is not None:
            temp_model = main_models.GetPipelineResponseBodySourceLogstore()
            self.logstore = temp_model.from_map(m.get('logstore'))

        if m.get('oss') is not None:
            temp_model = main_models.PipelineOssSource()
            self.oss = temp_model.from_map(m.get('oss'))

        if m.get('trajectory') is not None:
            temp_model = main_models.GetPipelineResponseBodySourceTrajectory()
            self.trajectory = temp_model.from_map(m.get('trajectory'))

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class GetPipelineResponseBodySourceTrajectory(DaraModel):
    def __init__(
        self,
        enrich: main_models.GetPipelineResponseBodySourceTrajectoryEnrich = None,
    ):
        # The trajectory enrichment configuration. It mounts trajectory data into the cleaning result based on the trace_id. When writing to a dataset, the data is stored in the fixed agent_trajectory column, and the column value is the trajectory JSON content.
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
            temp_model = main_models.GetPipelineResponseBodySourceTrajectoryEnrich()
            self.enrich = temp_model.from_map(m.get('enrich'))

        return self

class GetPipelineResponseBodySourceTrajectoryEnrich(DaraModel):
    def __init__(
        self,
        columns: List[str] = None,
        enabled: bool = None,
    ):
        # The list of enrichment columns. This parameter is retained for compatibility. The current implementation outputs a single fixed agent_trajectory column, and this parameter no longer affects the output.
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

class GetPipelineResponseBodySourceLogstore(DaraModel):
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

class GetPipelineResponseBodySourceInputFields(DaraModel):
    def __init__(
        self,
        name: str = None,
        type: str = None,
    ):
        # The field name.
        self.name = name
        # The field type. Valid values: text, long, double, and json.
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

class GetPipelineResponseBodySourceDataset(DaraModel):
    def __init__(
        self,
        dataset: str = None,
        filter: str = None,
        version: str = None,
    ):
        # The name of the source dataset.
        self.dataset = dataset
        # The data filter condition for the dataset.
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

class GetPipelineResponseBodySink(DaraModel):
    def __init__(
        self,
        condition: main_models.GetPipelineResponseBodySinkCondition = None,
        dataset: main_models.GetPipelineResponseBodySinkDataset = None,
        type: str = None,
    ):
        # The condition-based routing configuration. It is used only when sink.type is set to condition.
        self.condition = condition
        # The destination dataset configuration.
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
            temp_model = main_models.GetPipelineResponseBodySinkCondition()
            self.condition = temp_model.from_map(m.get('condition'))

        if m.get('dataset') is not None:
            temp_model = main_models.GetPipelineResponseBodySinkDataset()
            self.dataset = temp_model.from_map(m.get('dataset'))

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class GetPipelineResponseBodySinkDataset(DaraModel):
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

class GetPipelineResponseBodySinkCondition(DaraModel):
    def __init__(
        self,
        default_sink: main_models.GetPipelineResponseBodySinkConditionDefaultSink = None,
        match_mode: str = None,
        routes: List[main_models.GetPipelineResponseBodySinkConditionRoutes] = None,
    ):
        # The default write destination used when no condition route is matched.
        self.default_sink = default_sink
        # The route matching mode. Currently, only all is supported.
        self.match_mode = match_mode
        # The list of condition routes.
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
            temp_model = main_models.GetPipelineResponseBodySinkConditionDefaultSink()
            self.default_sink = temp_model.from_map(m.get('defaultSink'))

        if m.get('matchMode') is not None:
            self.match_mode = m.get('matchMode')

        self.routes = []
        if m.get('routes') is not None:
            for k1 in m.get('routes'):
                temp_model = main_models.GetPipelineResponseBodySinkConditionRoutes()
                self.routes.append(temp_model.from_map(k1))

        return self

class GetPipelineResponseBodySinkConditionRoutes(DaraModel):
    def __init__(
        self,
        expression: str = None,
        id: str = None,
        sink: main_models.GetPipelineResponseBodySinkConditionRoutesSink = None,
    ):
        # The route expression in Search Processing Language (SPL). Only where, project, and extend are supported.
        self.expression = expression
        # The route ID.
        self.id = id
        # The write destination for the route.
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
            temp_model = main_models.GetPipelineResponseBodySinkConditionRoutesSink()
            self.sink = temp_model.from_map(m.get('sink'))

        return self

class GetPipelineResponseBodySinkConditionRoutesSink(DaraModel):
    def __init__(
        self,
        dataset: main_models.GetPipelineResponseBodySinkConditionRoutesSinkDataset = None,
        type: str = None,
    ):
        # The destination dataset for the route.
        self.dataset = dataset
        # The route destination type. Currently, only dataset is supported.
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
            temp_model = main_models.GetPipelineResponseBodySinkConditionRoutesSinkDataset()
            self.dataset = temp_model.from_map(m.get('dataset'))

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class GetPipelineResponseBodySinkConditionRoutesSinkDataset(DaraModel):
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

class GetPipelineResponseBodySinkConditionDefaultSink(DaraModel):
    def __init__(
        self,
        dataset: main_models.GetPipelineResponseBodySinkConditionDefaultSinkDataset = None,
        type: str = None,
    ):
        # The default destination dataset.
        self.dataset = dataset
        # The default destination type. Currently, only dataset is supported.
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
            temp_model = main_models.GetPipelineResponseBodySinkConditionDefaultSinkDataset()
            self.dataset = temp_model.from_map(m.get('dataset'))

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class GetPipelineResponseBodySinkConditionDefaultSinkDataset(DaraModel):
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

class GetPipelineResponseBodyPipeline(DaraModel):
    def __init__(
        self,
        nodes: List[main_models.GetPipelineResponseBodyPipelineNodes] = None,
    ):
        # The list of nodes.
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
                temp_model = main_models.GetPipelineResponseBodyPipelineNodes()
                self.nodes.append(temp_model.from_map(k1))

        return self

class GetPipelineResponseBodyPipelineNodes(DaraModel):
    def __init__(
        self,
        id: str = None,
        parameters: Dict[str, Any] = None,
        type: str = None,
    ):
        # The ID of the node.
        self.id = id
        # The parameters of the node. It uses a key-value structure and varies based on the node type.
        self.parameters = parameters
        # The type of the node.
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

class GetPipelineResponseBodyExecutePolicy(DaraModel):
    def __init__(
        self,
        continuous: main_models.GetPipelineResponseBodyExecutePolicyContinuous = None,
        mode: str = None,
        run_once: main_models.GetPipelineResponseBodyExecutePolicyRunOnce = None,
        scheduled: main_models.GetPipelineResponseBodyExecutePolicyScheduled = None,
    ):
        # The configuration for continuous execution. This configuration is used when the type is trace. The processing frequency is a fixed value managed by the server.
        self.continuous = continuous
        # The execution mode, such as Scheduled or RunOnce.
        self.mode = mode
        # The configuration for running the task only once.
        self.run_once = run_once
        # The timed scheduling configuration.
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
            temp_model = main_models.GetPipelineResponseBodyExecutePolicyContinuous()
            self.continuous = temp_model.from_map(m.get('continuous'))

        if m.get('mode') is not None:
            self.mode = m.get('mode')

        if m.get('runOnce') is not None:
            temp_model = main_models.GetPipelineResponseBodyExecutePolicyRunOnce()
            self.run_once = temp_model.from_map(m.get('runOnce'))

        if m.get('scheduled') is not None:
            temp_model = main_models.GetPipelineResponseBodyExecutePolicyScheduled()
            self.scheduled = temp_model.from_map(m.get('scheduled'))

        return self

class GetPipelineResponseBodyExecutePolicyScheduled(DaraModel):
    def __init__(
        self,
        data_window: str = None,
        from_time: int = None,
        interval: str = None,
    ):
        # The data timestamp range for each execute. The format is [start,end), which includes the start time but excludes the end time. The calculation is based on the scheduled execute time from left to right. ±integer s/m/h/d indicates an offset, @s/m/h/d indicates rounding down, and 0s indicates the base time. The time is calculated in the UTC+8 time zone. For example, [-1d@d+12h,-1d@d+18h) indicates 12:00 to 18:00 on the previous day. This parameter applies only to epoch nodes that query Logstore data by data timestamp. It cannot be enabled together with border extension, and the end time cannot be later than the execute time.
        self.data_window = data_window
        # The scheduling start time. The value is a UNIX timestamp in milliseconds.
        self.from_time = from_time
        # The scheduling interval, such as 1h.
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

class GetPipelineResponseBodyExecutePolicyRunOnce(DaraModel):
    def __init__(
        self,
        from_time: int = None,
        to_time: int = None,
    ):
        # The start time for data processing. The value is a UNIX timestamp in milliseconds.
        self.from_time = from_time
        # The end time for data processing. The value is a UNIX timestamp in milliseconds.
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

class GetPipelineResponseBodyExecutePolicyContinuous(DaraModel):
    def __init__(
        self,
        from_time: int = None,
    ):
        # The bootstrap history start time. The value is a UNIX timestamp in seconds and shares the same precision as the start time in run-once or scheduled modes. Millisecond values greater than or equal to 1e12 are automatically converted. The cursor starts from this time, aligns with the grid, and catches up window by window. After catching up, it switches to minute intervals. By default, it starts from the current time and processes only incremental data.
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

