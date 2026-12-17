# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_agentloop20260520 import models as main_models
from darabonba.model import DaraModel

class PreviewPipelineRequest(DaraModel):
    def __init__(
        self,
        from_time: int = None,
        pipeline: main_models.PreviewPipelineRequestPipeline = None,
        source: main_models.PreviewPipelineRequestSource = None,
        to_time: int = None,
    ):
        # The start time of the preview data window, in Unix seconds. For OSS sources, the preview is based on objects or episodes, and the time window is ignored.
        self.from_time = from_time
        # The pipeline configuration, which defines the node orchestration.
        self.pipeline = pipeline
        # The data source of the pipeline.
        self.source = source
        # The end time of the preview data window, in Unix seconds. For OSS sources, the preview is based on objects or episodes, and the time window is ignored.
        self.to_time = to_time

    def validate(self):
        if self.pipeline:
            self.pipeline.validate()
        if self.source:
            self.source.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.from_time is not None:
            result['fromTime'] = self.from_time

        if self.pipeline is not None:
            result['pipeline'] = self.pipeline.to_map()

        if self.source is not None:
            result['source'] = self.source.to_map()

        if self.to_time is not None:
            result['toTime'] = self.to_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fromTime') is not None:
            self.from_time = m.get('fromTime')

        if m.get('pipeline') is not None:
            temp_model = main_models.PreviewPipelineRequestPipeline()
            self.pipeline = temp_model.from_map(m.get('pipeline'))

        if m.get('source') is not None:
            temp_model = main_models.PreviewPipelineRequestSource()
            self.source = temp_model.from_map(m.get('source'))

        if m.get('toTime') is not None:
            self.to_time = m.get('toTime')

        return self

class PreviewPipelineRequestSource(DaraModel):
    def __init__(
        self,
        dataset: main_models.PreviewPipelineRequestSourceDataset = None,
        input_fields: List[main_models.PreviewPipelineRequestSourceInputFields] = None,
        logstore: main_models.PreviewPipelineRequestSourceLogstore = None,
        oss: main_models.PipelineOssSource = None,
        trajectory: main_models.PreviewPipelineRequestSourceTrajectory = None,
        type: str = None,
    ):
        # The datasource config for the dataset in the current AgentSpace.
        self.dataset = dataset
        # The input fields and field types. For OSS sources, the server infers the input fields from the metadata. Omit source.inputFields.
        self.input_fields = input_fields
        # The datasource config for Simple Log Service (SLS) Logstore.
        self.logstore = logstore
        # When source.type is `oss`, format, region, roleArn, and uri in source.oss are all required. formatOptions can be omitted or passed as an empty object `{}`. The initial version has no available configuration keys. Non-empty objects and other JSON types return a parameter error.
        self.oss = oss
        # The trajectory data configuration. This parameter is optional and takes effect when type is `trace`. It obtains ATIF standard trajectory data from the trajectory cleansing service and extends it by feature.
        self.trajectory = trajectory
        # The data source type. Valid values: `logstore`, `dataset`, `trace`, and `oss`. `trace` indicates the trajectory signal-driven processing mode. If you select `oss`, specify source.oss.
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
            temp_model = main_models.PreviewPipelineRequestSourceDataset()
            self.dataset = temp_model.from_map(m.get('dataset'))

        self.input_fields = []
        if m.get('inputFields') is not None:
            for k1 in m.get('inputFields'):
                temp_model = main_models.PreviewPipelineRequestSourceInputFields()
                self.input_fields.append(temp_model.from_map(k1))

        if m.get('logstore') is not None:
            temp_model = main_models.PreviewPipelineRequestSourceLogstore()
            self.logstore = temp_model.from_map(m.get('logstore'))

        if m.get('oss') is not None:
            temp_model = main_models.PipelineOssSource()
            self.oss = temp_model.from_map(m.get('oss'))

        if m.get('trajectory') is not None:
            temp_model = main_models.PreviewPipelineRequestSourceTrajectory()
            self.trajectory = temp_model.from_map(m.get('trajectory'))

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class PreviewPipelineRequestSourceTrajectory(DaraModel):
    def __init__(
        self,
        enrich: main_models.PreviewPipelineRequestSourceTrajectoryEnrich = None,
    ):
        # The trajectory enrichment. Mounts trajectory data into the cleansing result by trace_id. When writing to a dataset, it uses the fixed column agent_trajectory to carry the data, where the column value is the trajectory JSON content.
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
            temp_model = main_models.PreviewPipelineRequestSourceTrajectoryEnrich()
            self.enrich = temp_model.from_map(m.get('enrich'))

        return self

class PreviewPipelineRequestSourceTrajectoryEnrich(DaraModel):
    def __init__(
        self,
        columns: List[str] = None,
        enabled: bool = None,
    ):
        # The enrichment column list. This parameter is retained for compatibility. The current implementation outputs a fixed single column agent_trajectory, and this parameter no longer affects the output.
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

class PreviewPipelineRequestSourceLogstore(DaraModel):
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
        # The filtered query statement (SLS query and analysis syntax).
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

class PreviewPipelineRequestSourceInputFields(DaraModel):
    def __init__(
        self,
        name: str = None,
        type: str = None,
    ):
        # The name of the field.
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

class PreviewPipelineRequestSourceDataset(DaraModel):
    def __init__(
        self,
        dataset: str = None,
        filter: str = None,
        version: str = None,
    ):
        # The name of the source dataset.
        self.dataset = dataset
        # The data filtering condition for the dataset.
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

class PreviewPipelineRequestPipeline(DaraModel):
    def __init__(
        self,
        nodes: List[main_models.PreviewPipelineRequestPipelineNodes] = None,
    ):
        # The list of processing nodes. For non-OSS sources, you must pass a non-empty array. For OSS sources, you can pass `[]` to preview directly. Audio, video (`media`), and MCAP (`mcap`) support only the `where`, `extend`, and `project` row-by-row processing nodes. The id of each node must be non-empty and unique within the same pipeline.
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
                temp_model = main_models.PreviewPipelineRequestPipelineNodes()
                self.nodes.append(temp_model.from_map(k1))

        return self

class PreviewPipelineRequestPipelineNodes(DaraModel):
    def __init__(
        self,
        id: str = None,
        parameters: Dict[str, Any] = None,
        type: str = None,
    ):
        # The ID of the node.
        self.id = id
        # The parameters of the node. This is a key-value structure and varies based on the node type.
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

