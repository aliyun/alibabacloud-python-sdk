# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeAvailableModelsRequest(DaraModel):
    def __init__(
        self,
        deploy_form: str = None,
        kube_type: str = None,
        model_name: str = None,
        model_type: str = None,
        pricing_only: bool = None,
        region_id: str = None,
        tune_arch: str = None,
    ):
        # The deployment form used for filtering. Valid values: shared and dedicated. This parameter is independent of the ModelType asset type.
        self.deploy_form = deploy_form
        # The Kubernetes cluster type, such as aideploy.
        self.kube_type = kube_type
        # The model name for exact matching. For custom models, you can also query by the registered asset name CustomModelName.
        self.model_name = model_name
        # The model type. Valid values: custom and public. If this parameter is not specified, all models are returned.
        self.model_type = model_type
        # Specifies whether to query only the pricing catalog. If this parameter is set to true, ModelName must be specified, and ModelType must be set to public or custom. If this parameter is explicitly set to false, the value is passed through as is. If this parameter is omitted, no default value is injected.
        self.pricing_only = pricing_only
        # The region ID.
        self.region_id = region_id
        # The model fine-tuning architecture. If this parameter is omitted, the platform uses the default value.
        self.tune_arch = tune_arch

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.deploy_form is not None:
            result['DeployForm'] = self.deploy_form

        if self.kube_type is not None:
            result['KubeType'] = self.kube_type

        if self.model_name is not None:
            result['ModelName'] = self.model_name

        if self.model_type is not None:
            result['ModelType'] = self.model_type

        if self.pricing_only is not None:
            result['PricingOnly'] = self.pricing_only

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.tune_arch is not None:
            result['TuneArch'] = self.tune_arch

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DeployForm') is not None:
            self.deploy_form = m.get('DeployForm')

        if m.get('KubeType') is not None:
            self.kube_type = m.get('KubeType')

        if m.get('ModelName') is not None:
            self.model_name = m.get('ModelName')

        if m.get('ModelType') is not None:
            self.model_type = m.get('ModelType')

        if m.get('PricingOnly') is not None:
            self.pricing_only = m.get('PricingOnly')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('TuneArch') is not None:
            self.tune_arch = m.get('TuneArch')

        return self

