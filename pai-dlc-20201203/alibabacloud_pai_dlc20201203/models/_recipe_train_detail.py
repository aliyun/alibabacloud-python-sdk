# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from alibabacloud_pai_dlc20201203 import models as main_models
from darabonba.model import DaraModel

class RecipeTrainDetail(DaraModel):
    def __init__(
        self,
        command: str = None,
        envs: Dict[str, str] = None,
        image: str = None,
        inference_image: str = None,
        inference_params_json: Dict[str, Any] = None,
        inference_resource: main_models.RecipeResource = None,
        inference_resource_id: int = None,
        is_default_detail: bool = None,
        model: str = None,
        renderer: str = None,
        runtime_minutes: int = None,
        save_interval_steps_default: int = None,
        train_resource: main_models.RecipeResource = None,
        train_resource_id: int = None,
        trainer_mode: str = None,
        training_params_json: Dict[str, Any] = None,
    ):
        # The training startup command in argv format. This parameter is optional. If left empty, the template does not specify a command, and the command is provided by pai.entrypoint in TrainingConfig or the string-type pai.entrypoint in TrainingParamsJson (module format) when the job is created. If all are missing, the job creation returns a 400 error: configuration.pai.entrypoint: nonempty argv required. When specified, it serves as the source of pai.entrypoint for the job. However, the string-type pai.entrypoint at the parameter level takes precedence (module format). In this case, the Command is stored but does not take effect. Templates in module format should be left empty instead of being filled with a placeholder command that is never executed.
        self.command = command
        # The template environment variables, in map<string,string> format. When a job is created, these variables are merged with the Envs in the request by key. If a key exists in both, the value in the request takes precedence. Credentials are prohibited. Names starting with _PAI_PRIVATE_ENV_ are rejected. Both the default value and an empty object indicate that the template does not set environment variables. Names reserved by the platform, such as HF_HOME, TMPDIR, and prefixes starting with RLS_, are not blocked during creation but are rejected during job creation.
        self.envs = envs
        # The training image. This parameter is optional. If left empty, the template does not specify an image, and the image is provided by JobSpecs[].Image when the job is created. If both are missing, the job creation returns a 400 error: JobSpecs.Image: must not be blank. When specified, the image must be pinned to a sha256 digest (name@sha256:<64-character hexadecimal>) or an explicit tag (name:tag). Bare image names with an implicit :latest tag are rejected.
        self.image = image
        # The inference-side rollout image. When specified, it must be pinned to a sha256 digest (name@sha256:<64-character hexadecimal>) or an explicit tag (name:tag). This image is consumed only when TrainerMode is set to DisaggregateAsync to build the rollout pool. In other modes, it is stored but does not take effect.
        self.inference_image = inference_image
        # The default parameter layer for the inference-side framework, represented as a raw JSON object. It always participates in merging in all Train modes, although the rollout pool itself is built only in DisaggregateAsync mode. Keys with the same name override those in TrainingParamsJson, which is consistent with the priority of TrainingConfig < RolloutConfig on the request side. In other modes, it is stored but does not take effect.
        self.inference_params_json = inference_params_json
        # The inference-side inline resource pool. You must specify either this parameter or InferenceResourceId. The resource must be of the inference type and is consumed only when TrainerMode is set to SeparateAsync. The specification shape is consistent with the training side, where pod_count in Specs represents the number of rollout replicas. It must not contain quota_id, as the quota is provided by CreateRLJob.ResourceId. When referencing an existing pool, the workspace scope and read permissions of the source Recipe must be met.
        self.inference_resource = inference_resource
        # The ID of the referenced existing inference-side resource pool row. You must specify either this parameter or InferenceResource. This parameter is consumed only when TrainerMode is set to SeparateAsync. If the ID does not exist, a Recipe.InvalidParameter (400) error is returned, and the original resource type validation is maintained. The row must be reachable from the source Recipe of the current tenant and workspace or a public official source Recipe, and must pass both the current paidlc:CreateRecipe and the source paidlc:GetRecipe authentication. Any readable source for the same row is sufficient, and SourceRecipeId is not required.
        self.inference_resource_id = inference_resource_id
        # Only platform callers can set this parameter to true, and they must still pass RAM authentication for the current WorkspaceId. Defaults published by custom recipes are limited to their respective workspaces. Defaults published by official presets are not bound to a user workspace and serve as a public official fallback. The inheritance mechanism first checks the default of the current workspace and then falls back to the public official default. If set to false, the record acts as a regular detail and does not participate in default inheritance. However, it can still be referenced by ID after passing read authentication for the source Recipe. Details in other empty workspaces are not automatically made public.
        self.is_default_detail = is_default_detail
        # The name of the model to which the child table belongs. If left empty, the Model of the main row is inherited.
        self.model = model
        # The configuration renderer. Valid values: hydra. In the first phase, only hydra is implemented. If left empty, the default value is used.
        self.renderer = renderer
        # The estimated runtime in minutes. The value must be greater than or equal to 0. Both 0 and the default value indicate that the template does not specify a runtime, and no upper limit is set for the job runtime. The platform does not provide a default value.
        self.runtime_minutes = runtime_minutes
        # The default checkpoint save interval in steps. The value must be greater than or equal to -1. A value of -1 indicates that checkpoints are not saved.
        self.save_interval_steps_default = save_interval_steps_default
        # The training-side inline resource pool. You must specify either this parameter or TrainResourceId. The inline resource must be of the train type. When referencing an existing pool, the workspace scope and read permissions of the source Recipe must be met.
        self.train_resource = train_resource
        # The ID of the referenced existing training-side resource pool row. You must specify either this parameter or TrainResource. If the ID does not exist, a Recipe.InvalidParameter (400) error is returned, and the original resource type validation is maintained. The row must be reachable from the source Recipe of the current tenant and workspace or a public official source Recipe, and must pass both the current paidlc:CreateRecipe and the source paidlc:GetRecipe authentication. Any readable source for the same row is sufficient, and SourceRecipeId is not required.
        self.train_resource_id = train_resource_id
        # The training and inference execution mode. Valid values: ColocateSync and DisaggregateAsync. The legacy spellings Sync and ColocateAsync are normalized to ColocateSync, and SeparateAsync is normalized to DisaggregateAsync. For DisaggregateAsync, the rollout side is provided by InferenceImage and InferenceResource. This parameter is not mandatory when creating a template. If missing, it is attributed to RecipeId or JobSpecs based on actionability during job creation. This parameter is specified by the caller and is not overridden by the platform.
        self.trainer_mode = trainer_mode
        # The default parameter layer for the training-side framework, represented as a raw JSON object. As a default value layer, reserved key validation is not performed during creation. When specified, it must be a valid JSON object. If it does not contain paths and experiment names, the job creation request must provide these keys.
        self.training_params_json = training_params_json

    def validate(self):
        if self.inference_resource:
            self.inference_resource.validate()
        if self.train_resource:
            self.train_resource.validate()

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

        if self.inference_image is not None:
            result['InferenceImage'] = self.inference_image

        if self.inference_params_json is not None:
            result['InferenceParamsJson'] = self.inference_params_json

        if self.inference_resource is not None:
            result['InferenceResource'] = self.inference_resource.to_map()

        if self.inference_resource_id is not None:
            result['InferenceResourceId'] = self.inference_resource_id

        if self.is_default_detail is not None:
            result['IsDefaultDetail'] = self.is_default_detail

        if self.model is not None:
            result['Model'] = self.model

        if self.renderer is not None:
            result['Renderer'] = self.renderer

        if self.runtime_minutes is not None:
            result['RuntimeMinutes'] = self.runtime_minutes

        if self.save_interval_steps_default is not None:
            result['SaveIntervalStepsDefault'] = self.save_interval_steps_default

        if self.train_resource is not None:
            result['TrainResource'] = self.train_resource.to_map()

        if self.train_resource_id is not None:
            result['TrainResourceId'] = self.train_resource_id

        if self.trainer_mode is not None:
            result['TrainerMode'] = self.trainer_mode

        if self.training_params_json is not None:
            result['TrainingParamsJson'] = self.training_params_json

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Command') is not None:
            self.command = m.get('Command')

        if m.get('Envs') is not None:
            self.envs = m.get('Envs')

        if m.get('Image') is not None:
            self.image = m.get('Image')

        if m.get('InferenceImage') is not None:
            self.inference_image = m.get('InferenceImage')

        if m.get('InferenceParamsJson') is not None:
            self.inference_params_json = m.get('InferenceParamsJson')

        if m.get('InferenceResource') is not None:
            temp_model = main_models.RecipeResource()
            self.inference_resource = temp_model.from_map(m.get('InferenceResource'))

        if m.get('InferenceResourceId') is not None:
            self.inference_resource_id = m.get('InferenceResourceId')

        if m.get('IsDefaultDetail') is not None:
            self.is_default_detail = m.get('IsDefaultDetail')

        if m.get('Model') is not None:
            self.model = m.get('Model')

        if m.get('Renderer') is not None:
            self.renderer = m.get('Renderer')

        if m.get('RuntimeMinutes') is not None:
            self.runtime_minutes = m.get('RuntimeMinutes')

        if m.get('SaveIntervalStepsDefault') is not None:
            self.save_interval_steps_default = m.get('SaveIntervalStepsDefault')

        if m.get('TrainResource') is not None:
            temp_model = main_models.RecipeResource()
            self.train_resource = temp_model.from_map(m.get('TrainResource'))

        if m.get('TrainResourceId') is not None:
            self.train_resource_id = m.get('TrainResourceId')

        if m.get('TrainerMode') is not None:
            self.trainer_mode = m.get('TrainerMode')

        if m.get('TrainingParamsJson') is not None:
            self.training_params_json = m.get('TrainingParamsJson')

        return self

