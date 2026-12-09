# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from alibabacloud_pai_dlc20201203 import models as main_models
from darabonba.model import DaraModel

class RecipeEvalDetail(DaraModel):
    def __init__(
        self,
        command: str = None,
        envs: Dict[str, str] = None,
        image: str = None,
        is_default_detail: bool = None,
        model: str = None,
        params_json: Dict[str, Any] = None,
        renderer: str = None,
        resource: main_models.RecipeResource = None,
        resource_id: int = None,
        runtime_minutes: int = None,
    ):
        # The evaluation startup command in argv format. This parameter is optional. If left empty, the template does not specify a command, and the caller must provide it when creating a job. The string-type pai.entrypoint at the parameter level takes precedence over this field. In this case, the Command is stored but does not take effect.
        self.command = command
        # The template environment variables in map<string,string> format. Evaluation jobs use the values from this child table, which are independent of the training child table because the images on both sides are different. When creating a job, these variables are merged with the Envs in the request by key. If a key exists in both, the value in the request takes precedence. Credentials are not allowed. Names starting with _PAI_PRIVATE_ENV_ are rejected.
        self.envs = envs
        # The evaluation image. This parameter is optional. If left empty, the template does not specify an image, and the caller must provide it when creating a job. If specified, it must be pinned to a SHA-256 digest (name@sha256:<64-bit hexadecimal>) or an explicit tag (name:tag). Bare image names with an implicit :latest tag are rejected.
        self.image = image
        # Only platform callers can set this parameter to true, and they must still pass RAM authentication for the current WorkspaceId. Custom-published defaults are restricted to their workspace. Official preset-published defaults are not bound to a user workspace and serve as a public official fallback. Inheritance first queries the default of the current workspace and then falls back to the public official default. A value of false indicates a normal detail that does not participate in default inheritance, but it can still be referenced by ID after passing the read authentication of the source Recipe. Details in other empty workspaces are not automatically made public.
        self.is_default_detail = is_default_detail
        # The name of the model to which the child table belongs. If left empty, the Model of the main row is inherited.
        self.model = model
        # The framework default parameter layer as a raw JSON object. It serves as the default value layer. Reserved key validation is not performed during creation. If specified, it must be valid JSON.
        self.params_json = params_json
        # The configuration renderer. Valid values: hydra. Only hydra is implemented in the first phase. If left empty, the default value is used.
        self.renderer = renderer
        # The inline resource pool. This parameter and ResourceId are mutually exclusive. The inline resource must be of the eval type. When referencing an existing pool, the workspace scope and read permissions of the source Recipe must be met.
        self.resource = resource
        # The ID of the existing evaluation resource pool row to reference. This parameter and Resource are mutually exclusive. If the ID does not exist, Recipe.InvalidParameter (400) is returned, and the original resource type validation is retained. The row must be reachable from the source Recipe of the current tenant and workspace or a public official source Recipe, and must pass the current paidlc:CreateRecipe and source paidlc:GetRecipe authentication. Any readable source for the same row is sufficient, and SourceRecipeId is not required.
        self.resource_id = resource_id
        # The estimated runtime duration in minutes. The value must be greater than or equal to 0. A value of 0 or the default value indicates that the template does not specify a duration, and no upper limit is set for the job runtime. No platform default value is applied.
        self.runtime_minutes = runtime_minutes

    def validate(self):
        if self.resource:
            self.resource.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.command is not None:
            result['Command'] = self.command

        if self.envs is not None:
            result['Envs'] = self.envs

        if self.image is not None:
            result['Image'] = self.image

        if self.is_default_detail is not None:
            result['IsDefaultDetail'] = self.is_default_detail

        if self.model is not None:
            result['Model'] = self.model

        if self.params_json is not None:
            result['ParamsJson'] = self.params_json

        if self.renderer is not None:
            result['Renderer'] = self.renderer

        if self.resource is not None:
            result['Resource'] = self.resource.to_map()

        if self.resource_id is not None:
            result['ResourceId'] = self.resource_id

        if self.runtime_minutes is not None:
            result['RuntimeMinutes'] = self.runtime_minutes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Command') is not None:
            self.command = m.get('Command')

        if m.get('Envs') is not None:
            self.envs = m.get('Envs')

        if m.get('Image') is not None:
            self.image = m.get('Image')

        if m.get('IsDefaultDetail') is not None:
            self.is_default_detail = m.get('IsDefaultDetail')

        if m.get('Model') is not None:
            self.model = m.get('Model')

        if m.get('ParamsJson') is not None:
            self.params_json = m.get('ParamsJson')

        if m.get('Renderer') is not None:
            self.renderer = m.get('Renderer')

        if m.get('Resource') is not None:
            temp_model = main_models.RecipeResource()
            self.resource = temp_model.from_map(m.get('Resource'))

        if m.get('ResourceId') is not None:
            self.resource_id = m.get('ResourceId')

        if m.get('RuntimeMinutes') is not None:
            self.runtime_minutes = m.get('RuntimeMinutes')

        return self

