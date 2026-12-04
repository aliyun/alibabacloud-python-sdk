# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_eds_aic20230930 import models as main_models
from darabonba.model import DaraModel

class ModifyJVSInstanceRequest(DaraModel):
    def __init__(
        self,
        agent_version: str = None,
        apply_to_all: bool = None,
        credit_config: List[main_models.ModifyJVSInstanceRequestCreditConfig] = None,
        display_config: main_models.ModifyJVSInstanceRequestDisplayConfig = None,
        image_id: str = None,
        instance_ids: List[str] = None,
        instance_name: str = None,
    ):
        # The target version of AI Engine, such as 2607W1. You can also set this parameter to latest to automatically resolve to the latest available version.
        self.agent_version = agent_version
        # Specifies whether to apply the configuration to all instances.
        self.apply_to_all = apply_to_all
        # The Credit limit configuration. If you submit the configuration multiple times, the subsequent configurations overwrite the previous ones.
        self.credit_config = credit_config
        # The custom display configuration. This parameter is optional. If you do not specify this parameter, the display configuration remains unchanged. If you specify this parameter, it must contain at least one valid sub-field. Empty objects or null values are not accepted. Unspecified sub-fields retain their saved values for the node. ResolutionWidth and ResolutionHeight must be specified together. If you specify only one of them, the InvalidDisplayConfig error is returned. Valid values for Dpi range from 120 to 600. Dpi is supported only by matrix (CPS) nodes. If the target node contains an instance group (VM), specifying Dpi returns the InvalidDpi error for the entire batch. The effective time varies by node type. Modifications to an instance group (VM) take effect immediately. Modifications to a matrix (CPS) take effect after the next container creation, such as a restart or reset. This operation does not automatically restart the node.
        self.display_config = display_config
        # The image ID.
        self.image_id = image_id
        # The list of instance IDs.
        self.instance_ids = instance_ids
        # The instance name.
        self.instance_name = instance_name

    def validate(self):
        if self.credit_config:
            for v1 in self.credit_config:
                 if v1:
                    v1.validate()
        if self.display_config:
            self.display_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_version is not None:
            result['AgentVersion'] = self.agent_version

        if self.apply_to_all is not None:
            result['ApplyToAll'] = self.apply_to_all

        result['CreditConfig'] = []
        if self.credit_config is not None:
            for k1 in self.credit_config:
                result['CreditConfig'].append(k1.to_map() if k1 else None)

        if self.display_config is not None:
            result['DisplayConfig'] = self.display_config.to_map()

        if self.image_id is not None:
            result['ImageId'] = self.image_id

        if self.instance_ids is not None:
            result['InstanceIds'] = self.instance_ids

        if self.instance_name is not None:
            result['InstanceName'] = self.instance_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AgentVersion') is not None:
            self.agent_version = m.get('AgentVersion')

        if m.get('ApplyToAll') is not None:
            self.apply_to_all = m.get('ApplyToAll')

        self.credit_config = []
        if m.get('CreditConfig') is not None:
            for k1 in m.get('CreditConfig'):
                temp_model = main_models.ModifyJVSInstanceRequestCreditConfig()
                self.credit_config.append(temp_model.from_map(k1))

        if m.get('DisplayConfig') is not None:
            temp_model = main_models.ModifyJVSInstanceRequestDisplayConfig()
            self.display_config = temp_model.from_map(m.get('DisplayConfig'))

        if m.get('ImageId') is not None:
            self.image_id = m.get('ImageId')

        if m.get('InstanceIds') is not None:
            self.instance_ids = m.get('InstanceIds')

        if m.get('InstanceName') is not None:
            self.instance_name = m.get('InstanceName')

        return self

class ModifyJVSInstanceRequestDisplayConfig(DaraModel):
    def __init__(
        self,
        dpi: int = None,
        resolution_height: int = None,
        resolution_width: int = None,
    ):
        # The display density in DPI. Valid values: 120 to 600. The value must be an integer. This parameter is supported only by the matrix (CPS) form. The instance group (VM) form does not support display density. If you specify this parameter for an instance group, InvalidDpi is returned for the entire batch. The display density for the instance group form is derived from the resolution. If you do not specify this parameter, the saved value of the node is retained.
        self.dpi = dpi
        # The resolution height in pixels. The value must be an even number. The valid values vary by instance form: 300 to 3000 for an instance group (VM), and 480 to 2640 for a matrix (CPS). This parameter must be specified together with ResolutionWidth. If you do not specify this parameter, the saved height of the node is retained. The width and height are validated separately, and there are no restrictions on the aspect ratio or the size relationship between width and height.
        self.resolution_height = resolution_height
        # The resolution width in pixels. The value must be an even number. The valid values vary by instance form: 300 to 3000 for an instance group (VM), and 480 to 2640 for a matrix (CPS). This parameter must be specified together with ResolutionHeight. If you do not specify this parameter, the saved width of the node is retained. If the value exceeds the valid range for the corresponding form, InvalidResolution is returned. The valid range for the matrix form is determined by the server configuration.
        self.resolution_width = resolution_width

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dpi is not None:
            result['Dpi'] = self.dpi

        if self.resolution_height is not None:
            result['ResolutionHeight'] = self.resolution_height

        if self.resolution_width is not None:
            result['ResolutionWidth'] = self.resolution_width

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Dpi') is not None:
            self.dpi = m.get('Dpi')

        if m.get('ResolutionHeight') is not None:
            self.resolution_height = m.get('ResolutionHeight')

        if m.get('ResolutionWidth') is not None:
            self.resolution_width = m.get('ResolutionWidth')

        return self

class ModifyJVSInstanceRequestCreditConfig(DaraModel):
    def __init__(
        self,
        credit_limit: int = None,
        limit_period: str = None,
    ):
        # The credit limit.
        self.credit_limit = credit_limit
        # The dimension of the current credit.
        self.limit_period = limit_period

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.credit_limit is not None:
            result['CreditLimit'] = self.credit_limit

        if self.limit_period is not None:
            result['LimitPeriod'] = self.limit_period

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreditLimit') is not None:
            self.credit_limit = m.get('CreditLimit')

        if m.get('LimitPeriod') is not None:
            self.limit_period = m.get('LimitPeriod')

        return self

