# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_apig20240327 import models as main_models
from darabonba.model import DaraModel

class PreviewLogicalModelUpdateRequest(DaraModel):
    def __init__(
        self,
        billing_mode: str = None,
        call_strategy: str = None,
        credit: main_models.PreviewLogicalModelUpdateRequestCredit = None,
        fallback_targets: List[main_models.PreviewLogicalModelUpdateRequestFallbackTargets] = None,
        name: str = None,
        response_model: str = None,
        routing_policy: str = None,
        slots: main_models.PreviewLogicalModelUpdateRequestSlots = None,
        targets: List[main_models.PreviewLogicalModelUpdateRequestTargets] = None,
    ):
        # The billing basis for FinOps credits. If Logical is specified, unified pricing is applied based on the entry. If Actual is specified, pricing is applied based on the actual executed model. The default value for creation is Actual. If omitted during an update, the original configuration is retained.
        self.billing_mode = billing_mode
        # The call strategy. Required for new Auto requests. Valid values: balanced, cheap, fast, and quality. The new version uses only the basic call name. Do not submit this parameter for Mapping or Weighted. The server performs conditional validation.
        self.call_strategy = call_strategy
        # The credit configuration. Provided only when Logical is specified. Specifies the credits per million tokens for input, output, and cache hits. All three fields are required and can be zero.
        self.credit = credit
        # The ordered fallback targets. Specify up to 5 targets. Targets are deduplicated by actual card ID. An empty array is allowed.
        # 
        # This parameter is required.
        self.fallback_targets = fallback_targets
        # The client logical call name. It must be encoded in UTF-8, up to 256 bytes in length, contain no whitespace or slashes, and not start with auto.
        # 
        # This parameter is required.
        self.name = name
        # The response model. If Actual is specified, the public name of the actual model is returned. If Logical is specified, the entry name is returned, including SSE.
        # 
        # This parameter is required.
        self.response_model = response_model
        # The routing policy. Valid values: Mapping, Weighted, and Auto. If Auto is specified, targets must be an empty array and slots is required.
        # 
        # This parameter is required.
        self.routing_policy = routing_policy
        # The slots. Required only for Auto. Specify 1 to 3 source cards for each of the simple, standard, and complex slots. Cards are globally deduplicated across the three slots by modelCardId. Omit this parameter for Mapping and Weighted.
        self.slots = slots
        # The primary targets. For Mapping, exactly one item is allowed. For Weighted, the sum of original relative weights must be greater than 0. For Auto, this must be an empty array.
        # 
        # This parameter is required.
        self.targets = targets

    def validate(self):
        if self.credit:
            self.credit.validate()
        if self.fallback_targets:
            for v1 in self.fallback_targets:
                 if v1:
                    v1.validate()
        if self.slots:
            self.slots.validate()
        if self.targets:
            for v1 in self.targets:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.billing_mode is not None:
            result['billingMode'] = self.billing_mode

        if self.call_strategy is not None:
            result['callStrategy'] = self.call_strategy

        if self.credit is not None:
            result['credit'] = self.credit.to_map()

        result['fallbackTargets'] = []
        if self.fallback_targets is not None:
            for k1 in self.fallback_targets:
                result['fallbackTargets'].append(k1.to_map() if k1 else None)

        if self.name is not None:
            result['name'] = self.name

        if self.response_model is not None:
            result['responseModel'] = self.response_model

        if self.routing_policy is not None:
            result['routingPolicy'] = self.routing_policy

        if self.slots is not None:
            result['slots'] = self.slots.to_map()

        result['targets'] = []
        if self.targets is not None:
            for k1 in self.targets:
                result['targets'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('billingMode') is not None:
            self.billing_mode = m.get('billingMode')

        if m.get('callStrategy') is not None:
            self.call_strategy = m.get('callStrategy')

        if m.get('credit') is not None:
            temp_model = main_models.PreviewLogicalModelUpdateRequestCredit()
            self.credit = temp_model.from_map(m.get('credit'))

        self.fallback_targets = []
        if m.get('fallbackTargets') is not None:
            for k1 in m.get('fallbackTargets'):
                temp_model = main_models.PreviewLogicalModelUpdateRequestFallbackTargets()
                self.fallback_targets.append(temp_model.from_map(k1))

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('responseModel') is not None:
            self.response_model = m.get('responseModel')

        if m.get('routingPolicy') is not None:
            self.routing_policy = m.get('routingPolicy')

        if m.get('slots') is not None:
            temp_model = main_models.PreviewLogicalModelUpdateRequestSlots()
            self.slots = temp_model.from_map(m.get('slots'))

        self.targets = []
        if m.get('targets') is not None:
            for k1 in m.get('targets'):
                temp_model = main_models.PreviewLogicalModelUpdateRequestTargets()
                self.targets.append(temp_model.from_map(k1))

        return self

class PreviewLogicalModelUpdateRequestTargets(DaraModel):
    def __init__(
        self,
        model_card_id: str = None,
        weight: int = None,
    ):
        # The actual source model card ID within the same instance, which uses the msc- prefix. VM or service overrides are not supported.
        # 
        # This parameter is required.
        self.model_card_id = model_card_id
        # The weight. Valid values: integers from 0 to 10000. The original value is saved. For Mapping, 0 is allowed.
        # 
        # This parameter is required.
        self.weight = weight

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.model_card_id is not None:
            result['modelCardId'] = self.model_card_id

        if self.weight is not None:
            result['weight'] = self.weight

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('modelCardId') is not None:
            self.model_card_id = m.get('modelCardId')

        if m.get('weight') is not None:
            self.weight = m.get('weight')

        return self

class PreviewLogicalModelUpdateRequestSlots(DaraModel):
    def __init__(
        self,
        complex: List[main_models.PreviewLogicalModelUpdateRequestSlotsComplex] = None,
        simple: List[main_models.PreviewLogicalModelUpdateRequestSlotsSimple] = None,
        standard: List[main_models.PreviewLogicalModelUpdateRequestSlotsStandard] = None,
    ):
        # The complex slot. Specify 1 to 3 source cards. Cards are globally deduplicated across the three slots by modelCardId.
        # 
        # This parameter is required.
        self.complex = complex
        # The simple slot. Specify 1 to 3 source cards. Cards are globally deduplicated across the three slots by modelCardId.
        # 
        # This parameter is required.
        self.simple = simple
        # The standard slot. Specify 1 to 3 source cards. Cards are globally deduplicated across the three slots by modelCardId.
        # 
        # This parameter is required.
        self.standard = standard

    def validate(self):
        if self.complex:
            for v1 in self.complex:
                 if v1:
                    v1.validate()
        if self.simple:
            for v1 in self.simple:
                 if v1:
                    v1.validate()
        if self.standard:
            for v1 in self.standard:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['complex'] = []
        if self.complex is not None:
            for k1 in self.complex:
                result['complex'].append(k1.to_map() if k1 else None)

        result['simple'] = []
        if self.simple is not None:
            for k1 in self.simple:
                result['simple'].append(k1.to_map() if k1 else None)

        result['standard'] = []
        if self.standard is not None:
            for k1 in self.standard:
                result['standard'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.complex = []
        if m.get('complex') is not None:
            for k1 in m.get('complex'):
                temp_model = main_models.PreviewLogicalModelUpdateRequestSlotsComplex()
                self.complex.append(temp_model.from_map(k1))

        self.simple = []
        if m.get('simple') is not None:
            for k1 in m.get('simple'):
                temp_model = main_models.PreviewLogicalModelUpdateRequestSlotsSimple()
                self.simple.append(temp_model.from_map(k1))

        self.standard = []
        if m.get('standard') is not None:
            for k1 in m.get('standard'):
                temp_model = main_models.PreviewLogicalModelUpdateRequestSlotsStandard()
                self.standard.append(temp_model.from_map(k1))

        return self

class PreviewLogicalModelUpdateRequestSlotsStandard(DaraModel):
    def __init__(
        self,
        model_card_id: str = None,
    ):
        # The actual source card ID within the same instance, which uses the msc- prefix. VM or service overrides are not supported.
        # 
        # This parameter is required.
        self.model_card_id = model_card_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.model_card_id is not None:
            result['modelCardId'] = self.model_card_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('modelCardId') is not None:
            self.model_card_id = m.get('modelCardId')

        return self

class PreviewLogicalModelUpdateRequestSlotsSimple(DaraModel):
    def __init__(
        self,
        model_card_id: str = None,
    ):
        # The actual source card ID within the same instance, which uses the msc- prefix. VM or service overrides are not supported.
        # 
        # This parameter is required.
        self.model_card_id = model_card_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.model_card_id is not None:
            result['modelCardId'] = self.model_card_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('modelCardId') is not None:
            self.model_card_id = m.get('modelCardId')

        return self

class PreviewLogicalModelUpdateRequestSlotsComplex(DaraModel):
    def __init__(
        self,
        model_card_id: str = None,
    ):
        # The actual source card ID within the same instance, which uses the msc- prefix. VM or service overrides are not supported.
        # 
        # This parameter is required.
        self.model_card_id = model_card_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.model_card_id is not None:
            result['modelCardId'] = self.model_card_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('modelCardId') is not None:
            self.model_card_id = m.get('modelCardId')

        return self

class PreviewLogicalModelUpdateRequestFallbackTargets(DaraModel):
    def __init__(
        self,
        model_card_id: str = None,
    ):
        # The actual source card ID within the same instance.
        # 
        # This parameter is required.
        self.model_card_id = model_card_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.model_card_id is not None:
            result['modelCardId'] = self.model_card_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('modelCardId') is not None:
            self.model_card_id = m.get('modelCardId')

        return self

class PreviewLogicalModelUpdateRequestCredit(DaraModel):
    def __init__(
        self,
        cache_cost: float = None,
        input_cost: float = None,
        output_cost: float = None,
        type: str = None,
    ):
        # The unit price per million cache hit tokens, in credits. The value cannot be less than 0.
        self.cache_cost = cache_cost
        # The unit price per million input tokens, in credits. The cached portion is billed based on cacheCost. The value cannot be less than 0.
        self.input_cost = input_cost
        # The unit price per million output tokens, in credits. The value cannot be less than 0.
        self.output_cost = output_cost
        # The pricing type. Valid values: fixed, which indicates that credits are deducted based on a fixed unit price.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cache_cost is not None:
            result['cacheCost'] = self.cache_cost

        if self.input_cost is not None:
            result['inputCost'] = self.input_cost

        if self.output_cost is not None:
            result['outputCost'] = self.output_cost

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('cacheCost') is not None:
            self.cache_cost = m.get('cacheCost')

        if m.get('inputCost') is not None:
            self.input_cost = m.get('inputCost')

        if m.get('outputCost') is not None:
            self.output_cost = m.get('outputCost')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

