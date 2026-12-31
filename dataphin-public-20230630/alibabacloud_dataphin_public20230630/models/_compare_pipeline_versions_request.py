# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class ComparePipelineVersionsRequest(DaraModel):
    def __init__(
        self,
        compare_command: main_models.ComparePipelineVersionsRequestCompareCommand = None,
        context: main_models.ComparePipelineVersionsRequestContext = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
    ):
        # Specifies the pipeline and version numbers to be compared. If only PipelineId is provided, the current draft and the online version are compared.
        # 
        # This parameter is required.
        self.compare_command = compare_command
        # The request context information.
        # 
        # This parameter is required.
        self.context = context
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The operator user ID.
        self.op_user_id = op_user_id

    def validate(self):
        if self.compare_command:
            self.compare_command.validate()
        if self.context:
            self.context.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.compare_command is not None:
            result['CompareCommand'] = self.compare_command.to_map()

        if self.context is not None:
            result['Context'] = self.context.to_map()

        if self.op_tenant_id is not None:
            result['OpTenantId'] = self.op_tenant_id

        if self.op_user_id is not None:
            result['OpUserId'] = self.op_user_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CompareCommand') is not None:
            temp_model = main_models.ComparePipelineVersionsRequestCompareCommand()
            self.compare_command = temp_model.from_map(m.get('CompareCommand'))

        if m.get('Context') is not None:
            temp_model = main_models.ComparePipelineVersionsRequestContext()
            self.context = temp_model.from_map(m.get('Context'))

        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        return self

class ComparePipelineVersionsRequestContext(DaraModel):
    def __init__(
        self,
        env: str = None,
        project_id: int = None,
    ):
        # The current operation environment. DEV indicates the development environment, and PROD indicates the production environment.
        # 
        # This parameter is required.
        self.env = env
        # The ID of the project to which the task to be operated belongs. Workflows support only BASIC projects.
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

class ComparePipelineVersionsRequestCompareCommand(DaraModel):
    def __init__(
        self,
        left_version: int = None,
        pipeline_id: int = None,
        right_version: int = None,
    ):
        # The left commit version number, which is obtained from the Version parameter of ListPipelineVersions. If this parameter is omitted, the current draft is used.
        self.left_version = left_version
        # The pipeline ID of the task.
        # 
        # This parameter is required.
        self.pipeline_id = pipeline_id
        # The right commit version number. If this parameter is omitted, the latest submitted version is used for BASIC projects, and the latest published version is used for dual-environment projects. Specify this parameter when no online version is available.
        self.right_version = right_version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.left_version is not None:
            result['LeftVersion'] = self.left_version

        if self.pipeline_id is not None:
            result['PipelineId'] = self.pipeline_id

        if self.right_version is not None:
            result['RightVersion'] = self.right_version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('LeftVersion') is not None:
            self.left_version = m.get('LeftVersion')

        if m.get('PipelineId') is not None:
            self.pipeline_id = m.get('PipelineId')

        if m.get('RightVersion') is not None:
            self.right_version = m.get('RightVersion')

        return self

