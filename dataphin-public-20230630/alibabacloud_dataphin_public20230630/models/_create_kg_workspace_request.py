# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class CreateKgWorkspaceRequest(DaraModel):
    def __init__(
        self,
        create_command: main_models.CreateKgWorkspaceRequestCreateCommand = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
    ):
        # The request to create a knowledge graph workspace.
        # 
        # This parameter is required.
        self.create_command = create_command
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The operator user ID.
        self.op_user_id = op_user_id

    def validate(self):
        if self.create_command:
            self.create_command.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_command is not None:
            result['CreateCommand'] = self.create_command.to_map()

        if self.op_tenant_id is not None:
            result['OpTenantId'] = self.op_tenant_id

        if self.op_user_id is not None:
            result['OpUserId'] = self.op_user_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreateCommand') is not None:
            temp_model = main_models.CreateKgWorkspaceRequestCreateCommand()
            self.create_command = temp_model.from_map(m.get('CreateCommand'))

        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        return self

class CreateKgWorkspaceRequestCreateCommand(DaraModel):
    def __init__(
        self,
        db_name: str = None,
        description: str = None,
        ds_id: str = None,
        ds_type: str = None,
        name: str = None,
        ref_embedding_llm: main_models.CreateKgWorkspaceRequestCreateCommandRefEmbeddingLlm = None,
    ):
        # The database name of the referenced graph engine data source.
        # 
        # This parameter is required.
        self.db_name = db_name
        # The description of the knowledge graph workspace.
        self.description = description
        # The ID of the referenced graph engine data source.
        # 
        # This parameter is required.
        self.ds_id = ds_id
        # The type of the referenced graph engine data source. Valid values: NEO4J and LINDORM.
        # 
        # This parameter is required.
        self.ds_type = ds_type
        # The name of the knowledge graph workspace.
        # 
        # This parameter is required.
        self.name = name
        # The referenced embedding model. If this parameter is not specified, no embedding model is configured for the workspace.
        # 
        # This parameter is required.
        self.ref_embedding_llm = ref_embedding_llm

    def validate(self):
        if self.ref_embedding_llm:
            self.ref_embedding_llm.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.db_name is not None:
            result['DbName'] = self.db_name

        if self.description is not None:
            result['Description'] = self.description

        if self.ds_id is not None:
            result['DsId'] = self.ds_id

        if self.ds_type is not None:
            result['DsType'] = self.ds_type

        if self.name is not None:
            result['Name'] = self.name

        if self.ref_embedding_llm is not None:
            result['RefEmbeddingLlm'] = self.ref_embedding_llm.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DbName') is not None:
            self.db_name = m.get('DbName')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DsId') is not None:
            self.ds_id = m.get('DsId')

        if m.get('DsType') is not None:
            self.ds_type = m.get('DsType')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('RefEmbeddingLlm') is not None:
            temp_model = main_models.CreateKgWorkspaceRequestCreateCommandRefEmbeddingLlm()
            self.ref_embedding_llm = temp_model.from_map(m.get('RefEmbeddingLlm'))

        return self

class CreateKgWorkspaceRequestCreateCommandRefEmbeddingLlm(DaraModel):
    def __init__(
        self,
        dimensions: int = None,
        model_id: int = None,
        provider_id: int = None,
    ):
        # The vector dimensions of the embedding model.
        # 
        # This parameter is required.
        self.dimensions = dimensions
        # The ID of the model.
        # 
        # This parameter is required.
        self.model_id = model_id
        # The ID of the provider.
        # 
        # This parameter is required.
        self.provider_id = provider_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dimensions is not None:
            result['Dimensions'] = self.dimensions

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.provider_id is not None:
            result['ProviderId'] = self.provider_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Dimensions') is not None:
            self.dimensions = m.get('Dimensions')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('ProviderId') is not None:
            self.provider_id = m.get('ProviderId')

        return self

