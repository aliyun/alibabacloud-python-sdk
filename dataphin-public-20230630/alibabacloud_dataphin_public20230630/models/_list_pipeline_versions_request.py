# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class ListPipelineVersionsRequest(DaraModel):
    def __init__(
        self,
        context: main_models.ListPipelineVersionsRequestContext = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
        query_id: main_models.ListPipelineVersionsRequestQueryId = None,
    ):
        # The request context information.
        # 
        # This parameter is required.
        self.context = context
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The ID of the operating user.
        self.op_user_id = op_user_id
        # The task identifier used to query submit records. You must specify one and only one of PipelineId, FileId, or NodeId.
        # 
        # This parameter is required.
        self.query_id = query_id

    def validate(self):
        if self.context:
            self.context.validate()
        if self.query_id:
            self.query_id.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.context is not None:
            result['Context'] = self.context.to_map()

        if self.op_tenant_id is not None:
            result['OpTenantId'] = self.op_tenant_id

        if self.op_user_id is not None:
            result['OpUserId'] = self.op_user_id

        if self.query_id is not None:
            result['QueryId'] = self.query_id.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Context') is not None:
            temp_model = main_models.ListPipelineVersionsRequestContext()
            self.context = temp_model.from_map(m.get('Context'))

        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        if m.get('QueryId') is not None:
            temp_model = main_models.ListPipelineVersionsRequestQueryId()
            self.query_id = temp_model.from_map(m.get('QueryId'))

        return self

class ListPipelineVersionsRequestQueryId(DaraModel):
    def __init__(
        self,
        file_id: int = None,
        node_id: str = None,
        pipeline_id: int = None,
    ):
        # The file ID corresponding to the task. This parameter is mutually exclusive with the other two task identifiers. Specify only one of the three.
        self.file_id = file_id
        # The scheduling node ID corresponding to the task. This parameter is mutually exclusive with the other two task identifiers. Specify only one of the three.
        self.node_id = node_id
        # The pipeline ID of the task. This parameter is mutually exclusive with the other two task identifiers. Specify only one of the three.
        self.pipeline_id = pipeline_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.file_id is not None:
            result['FileId'] = self.file_id

        if self.node_id is not None:
            result['NodeId'] = self.node_id

        if self.pipeline_id is not None:
            result['PipelineId'] = self.pipeline_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FileId') is not None:
            self.file_id = m.get('FileId')

        if m.get('NodeId') is not None:
            self.node_id = m.get('NodeId')

        if m.get('PipelineId') is not None:
            self.pipeline_id = m.get('PipelineId')

        return self

class ListPipelineVersionsRequestContext(DaraModel):
    def __init__(
        self,
        env: str = None,
        project_id: int = None,
    ):
        # The current operating environment. Valid values: DEV: the development environment. PROD: the production environment.
        # 
        # This parameter is required.
        self.env = env
        # The ID of the project to which the task to be operated belongs. Workflows only support BASIC projects.
        # 
        # This parameter is required.
        self.project_id = project_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.env is not None:
            result['Env'] = self.env

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Env') is not None:
            self.env = m.get('Env')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

