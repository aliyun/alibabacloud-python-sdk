# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_apig20240327 import models as main_models
from darabonba.model import DaraModel

class GetConsumerAccessOverviewResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.GetConsumerAccessOverviewResponseBodyData = None,
        message: str = None,
        request_id: str = None,
    ):
        # The response status code. Ok indicates a successful request, and a specific business error code indicates a failed request.
        self.code = code
        # The business result returned by the consumer operation.
        self.data = data
        # The response message that describes the request processing result.
        self.message = message
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('data') is not None:
            temp_model = main_models.GetConsumerAccessOverviewResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class GetConsumerAccessOverviewResponseBodyData(DaraModel):
    def __init__(
        self,
        complete: bool = None,
        gateway: main_models.GetConsumerAccessOverviewResponseBodyDataGateway = None,
        identity_description: str = None,
        impacts: List[main_models.GetConsumerAccessOverviewResponseBodyDataImpacts] = None,
        model_rpm_limits: List[main_models.GetConsumerAccessOverviewResponseBodyDataModelRpmLimits] = None,
        model_tpm_limits: List[main_models.GetConsumerAccessOverviewResponseBodyDataModelTpmLimits] = None,
        quotas: List[main_models.GetConsumerAccessOverviewResponseBodyDataQuotas] = None,
        resources: List[main_models.GetConsumerAccessOverviewResponseBodyDataResources] = None,
    ):
        # Indicates whether the query result is complete. A successful response returns a complete projection.
        self.complete = complete
        # The identifier and name of the gateway in the current context.
        self.gateway = gateway
        # The description text of the consumer.
        self.identity_description = identity_description
        # The impact of authorization configurations for the consumer in readable gateways within the local region.
        self.impacts = impacts
        # The list of models in the target dedicated instance that have a configured global limit or current consumer limit. Returned when includeModelRpm is set to true. An empty array is returned if no matching models are found.
        self.model_rpm_limits = model_rpm_limits
        # The list of models with configured global or consumer-specific TPM limits in the target dedicated instance. Returned when includeModelTpm is set to true. An empty array is returned if no matching models exist.
        self.model_tpm_limits = model_tpm_limits
        # The quota rules and usage for the consumer and its associated consumer groups.
        self.quotas = quotas
        # The collection of resources for which the consumer is authorized.
        self.resources = resources

    def validate(self):
        if self.gateway:
            self.gateway.validate()
        if self.impacts:
            for v1 in self.impacts:
                 if v1:
                    v1.validate()
        if self.model_rpm_limits:
            for v1 in self.model_rpm_limits:
                 if v1:
                    v1.validate()
        if self.model_tpm_limits:
            for v1 in self.model_tpm_limits:
                 if v1:
                    v1.validate()
        if self.quotas:
            for v1 in self.quotas:
                 if v1:
                    v1.validate()
        if self.resources:
            for v1 in self.resources:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.complete is not None:
            result['complete'] = self.complete

        if self.gateway is not None:
            result['gateway'] = self.gateway.to_map()

        if self.identity_description is not None:
            result['identityDescription'] = self.identity_description

        result['impacts'] = []
        if self.impacts is not None:
            for k1 in self.impacts:
                result['impacts'].append(k1.to_map() if k1 else None)

        result['modelRpmLimits'] = []
        if self.model_rpm_limits is not None:
            for k1 in self.model_rpm_limits:
                result['modelRpmLimits'].append(k1.to_map() if k1 else None)

        result['modelTpmLimits'] = []
        if self.model_tpm_limits is not None:
            for k1 in self.model_tpm_limits:
                result['modelTpmLimits'].append(k1.to_map() if k1 else None)

        result['quotas'] = []
        if self.quotas is not None:
            for k1 in self.quotas:
                result['quotas'].append(k1.to_map() if k1 else None)

        result['resources'] = []
        if self.resources is not None:
            for k1 in self.resources:
                result['resources'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('complete') is not None:
            self.complete = m.get('complete')

        if m.get('gateway') is not None:
            temp_model = main_models.GetConsumerAccessOverviewResponseBodyDataGateway()
            self.gateway = temp_model.from_map(m.get('gateway'))

        if m.get('identityDescription') is not None:
            self.identity_description = m.get('identityDescription')

        self.impacts = []
        if m.get('impacts') is not None:
            for k1 in m.get('impacts'):
                temp_model = main_models.GetConsumerAccessOverviewResponseBodyDataImpacts()
                self.impacts.append(temp_model.from_map(k1))

        self.model_rpm_limits = []
        if m.get('modelRpmLimits') is not None:
            for k1 in m.get('modelRpmLimits'):
                temp_model = main_models.GetConsumerAccessOverviewResponseBodyDataModelRpmLimits()
                self.model_rpm_limits.append(temp_model.from_map(k1))

        self.model_tpm_limits = []
        if m.get('modelTpmLimits') is not None:
            for k1 in m.get('modelTpmLimits'):
                temp_model = main_models.GetConsumerAccessOverviewResponseBodyDataModelTpmLimits()
                self.model_tpm_limits.append(temp_model.from_map(k1))

        self.quotas = []
        if m.get('quotas') is not None:
            for k1 in m.get('quotas'):
                temp_model = main_models.GetConsumerAccessOverviewResponseBodyDataQuotas()
                self.quotas.append(temp_model.from_map(k1))

        self.resources = []
        if m.get('resources') is not None:
            for k1 in m.get('resources'):
                temp_model = main_models.GetConsumerAccessOverviewResponseBodyDataResources()
                self.resources.append(temp_model.from_map(k1))

        return self

class GetConsumerAccessOverviewResponseBodyDataResources(DaraModel):
    def __init__(
        self,
        all_models: bool = None,
        all_tools: bool = None,
        consumer_group_name: str = None,
        entitlement_state: main_models.GetConsumerAccessOverviewResponseBodyDataResourcesEntitlementState = None,
        expire_time: str = None,
        model_groups: List[main_models.GetConsumerAccessOverviewResponseBodyDataResourcesModelGroups] = None,
        models: List[main_models.GetConsumerAccessOverviewResponseBodyDataResourcesModels] = None,
        name: str = None,
        resource_id: str = None,
        resource_type: str = None,
        tools: List[str] = None,
    ):
        # Specifies whether the authorization scope of the resource includes all models.
        self.all_models = all_models
        # Specifies whether the authorization scope of the MCP resource includes all tools.
        self.all_tools = all_tools
        # The name of the consumer group that grants this authorization.
        self.consumer_group_name = consumer_group_name
        # The desired and applied states of the model entitlement projection. Omitted when no state row exists.
        self.entitlement_state = entitlement_state
        # Null for long-term authorizations. Formatted as RFC3339 for short-term authorizations that support lossless projection. Omitted when unknown.
        self.expire_time = expire_time
        # The accessible model groups and their model collections.
        self.model_groups = model_groups
        # The list of accessible model endpoints within the current resource scope.
        self.models = models
        # The name of the consumer.
        self.name = name
        # The immutable identifier of the authorized resource.
        self.resource_id = resource_id
        # The resource type. Valid values: ModelApi, MCP, and Agent.
        self.resource_type = resource_type
        # The list of MCP tool names that can be called within the resource scope.
        self.tools = tools

    def validate(self):
        if self.entitlement_state:
            self.entitlement_state.validate()
        if self.model_groups:
            for v1 in self.model_groups:
                 if v1:
                    v1.validate()
        if self.models:
            for v1 in self.models:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.all_models is not None:
            result['allModels'] = self.all_models

        if self.all_tools is not None:
            result['allTools'] = self.all_tools

        if self.consumer_group_name is not None:
            result['consumerGroupName'] = self.consumer_group_name

        if self.entitlement_state is not None:
            result['entitlementState'] = self.entitlement_state.to_map()

        if self.expire_time is not None:
            result['expireTime'] = self.expire_time

        result['modelGroups'] = []
        if self.model_groups is not None:
            for k1 in self.model_groups:
                result['modelGroups'].append(k1.to_map() if k1 else None)

        result['models'] = []
        if self.models is not None:
            for k1 in self.models:
                result['models'].append(k1.to_map() if k1 else None)

        if self.name is not None:
            result['name'] = self.name

        if self.resource_id is not None:
            result['resourceId'] = self.resource_id

        if self.resource_type is not None:
            result['resourceType'] = self.resource_type

        if self.tools is not None:
            result['tools'] = self.tools

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('allModels') is not None:
            self.all_models = m.get('allModels')

        if m.get('allTools') is not None:
            self.all_tools = m.get('allTools')

        if m.get('consumerGroupName') is not None:
            self.consumer_group_name = m.get('consumerGroupName')

        if m.get('entitlementState') is not None:
            temp_model = main_models.GetConsumerAccessOverviewResponseBodyDataResourcesEntitlementState()
            self.entitlement_state = temp_model.from_map(m.get('entitlementState'))

        if m.get('expireTime') is not None:
            self.expire_time = m.get('expireTime')

        self.model_groups = []
        if m.get('modelGroups') is not None:
            for k1 in m.get('modelGroups'):
                temp_model = main_models.GetConsumerAccessOverviewResponseBodyDataResourcesModelGroups()
                self.model_groups.append(temp_model.from_map(k1))

        self.models = []
        if m.get('models') is not None:
            for k1 in m.get('models'):
                temp_model = main_models.GetConsumerAccessOverviewResponseBodyDataResourcesModels()
                self.models.append(temp_model.from_map(k1))

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('resourceId') is not None:
            self.resource_id = m.get('resourceId')

        if m.get('resourceType') is not None:
            self.resource_type = m.get('resourceType')

        if m.get('tools') is not None:
            self.tools = m.get('tools')

        return self

class GetConsumerAccessOverviewResponseBodyDataResourcesModels(DaraModel):
    def __init__(
        self,
        consumer_group_name: str = None,
        model_card_id: str = None,
        model_source_id: str = None,
        model_source_name: str = None,
        model_type: str = None,
        name: str = None,
    ):
        # The name of the consumer group that grants this authorization.
        self.consumer_group_name = consumer_group_name
        # The model identifier. A source model card ID is used for a standard model, and a vm- prefix identifier is used for a logical model endpoint.
        self.model_card_id = model_card_id
        # The model source ID, which is the modelSourceId returned by CreateAiModelSource.
        self.model_source_id = model_source_id
        # The display name of the model source.
        self.model_source_name = model_source_name
        # The model type. Valid values: Model and LogicalModel.
        self.model_type = model_type
        # The name of the consumer.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.consumer_group_name is not None:
            result['consumerGroupName'] = self.consumer_group_name

        if self.model_card_id is not None:
            result['modelCardId'] = self.model_card_id

        if self.model_source_id is not None:
            result['modelSourceId'] = self.model_source_id

        if self.model_source_name is not None:
            result['modelSourceName'] = self.model_source_name

        if self.model_type is not None:
            result['modelType'] = self.model_type

        if self.name is not None:
            result['name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('consumerGroupName') is not None:
            self.consumer_group_name = m.get('consumerGroupName')

        if m.get('modelCardId') is not None:
            self.model_card_id = m.get('modelCardId')

        if m.get('modelSourceId') is not None:
            self.model_source_id = m.get('modelSourceId')

        if m.get('modelSourceName') is not None:
            self.model_source_name = m.get('modelSourceName')

        if m.get('modelType') is not None:
            self.model_type = m.get('modelType')

        if m.get('name') is not None:
            self.name = m.get('name')

        return self

class GetConsumerAccessOverviewResponseBodyDataResourcesModelGroups(DaraModel):
    def __init__(
        self,
        consumer_group_name: str = None,
        model_group_id: str = None,
        models: List[main_models.GetConsumerAccessOverviewResponseBodyDataResourcesModelGroupsModels] = None,
        name: str = None,
    ):
        # The name of the consumer group that grants this authorization.
        self.consumer_group_name = consumer_group_name
        # The model group ID, which is the modelGroupId returned by CreateModelGroup.
        self.model_group_id = model_group_id
        # The list of accessible model endpoints within the current resource scope.
        self.models = models
        # The name of the consumer.
        self.name = name

    def validate(self):
        if self.models:
            for v1 in self.models:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.consumer_group_name is not None:
            result['consumerGroupName'] = self.consumer_group_name

        if self.model_group_id is not None:
            result['modelGroupId'] = self.model_group_id

        result['models'] = []
        if self.models is not None:
            for k1 in self.models:
                result['models'].append(k1.to_map() if k1 else None)

        if self.name is not None:
            result['name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('consumerGroupName') is not None:
            self.consumer_group_name = m.get('consumerGroupName')

        if m.get('modelGroupId') is not None:
            self.model_group_id = m.get('modelGroupId')

        self.models = []
        if m.get('models') is not None:
            for k1 in m.get('models'):
                temp_model = main_models.GetConsumerAccessOverviewResponseBodyDataResourcesModelGroupsModels()
                self.models.append(temp_model.from_map(k1))

        if m.get('name') is not None:
            self.name = m.get('name')

        return self

class GetConsumerAccessOverviewResponseBodyDataResourcesModelGroupsModels(DaraModel):
    def __init__(
        self,
        consumer_group_name: str = None,
        model_card_id: str = None,
        model_source_id: str = None,
        model_source_name: str = None,
        model_type: str = None,
        name: str = None,
    ):
        # The name of the consumer group that grants this authorization.
        self.consumer_group_name = consumer_group_name
        # The model identifier. A source model card ID is used for a standard model, and a vm- prefix identifier is used for a logical model endpoint.
        self.model_card_id = model_card_id
        # The model source ID, which is the modelSourceId returned by CreateAiModelSource.
        self.model_source_id = model_source_id
        # The display name of the model source.
        self.model_source_name = model_source_name
        # The model type. Valid values: Model and LogicalModel.
        self.model_type = model_type
        # The name of the consumer.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.consumer_group_name is not None:
            result['consumerGroupName'] = self.consumer_group_name

        if self.model_card_id is not None:
            result['modelCardId'] = self.model_card_id

        if self.model_source_id is not None:
            result['modelSourceId'] = self.model_source_id

        if self.model_source_name is not None:
            result['modelSourceName'] = self.model_source_name

        if self.model_type is not None:
            result['modelType'] = self.model_type

        if self.name is not None:
            result['name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('consumerGroupName') is not None:
            self.consumer_group_name = m.get('consumerGroupName')

        if m.get('modelCardId') is not None:
            self.model_card_id = m.get('modelCardId')

        if m.get('modelSourceId') is not None:
            self.model_source_id = m.get('modelSourceId')

        if m.get('modelSourceName') is not None:
            self.model_source_name = m.get('modelSourceName')

        if m.get('modelType') is not None:
            self.model_type = m.get('modelType')

        if m.get('name') is not None:
            self.name = m.get('name')

        return self

class GetConsumerAccessOverviewResponseBodyDataResourcesEntitlementState(DaraModel):
    def __init__(
        self,
        applied_revision: int = None,
        desired_revision: int = None,
        error_message: str = None,
        status: str = None,
    ):
        # The applied authorization revision number.
        self.applied_revision = applied_revision
        # The expected authorization revision number to be delivered.
        self.desired_revision = desired_revision
        # The error description when processing fails. Empty when no error occurs.
        self.error_message = error_message
        # The entitlement delivery status. Valid values: Pending, Applying, Committed, and Failed.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.applied_revision is not None:
            result['appliedRevision'] = self.applied_revision

        if self.desired_revision is not None:
            result['desiredRevision'] = self.desired_revision

        if self.error_message is not None:
            result['errorMessage'] = self.error_message

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('appliedRevision') is not None:
            self.applied_revision = m.get('appliedRevision')

        if m.get('desiredRevision') is not None:
            self.desired_revision = m.get('desiredRevision')

        if m.get('errorMessage') is not None:
            self.error_message = m.get('errorMessage')

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

class GetConsumerAccessOverviewResponseBodyDataQuotas(DaraModel):
    def __init__(
        self,
        limit: int = None,
        name: str = None,
        period_multiplier: int = None,
        period_type: str = None,
        rule_id: str = None,
        subject_id: str = None,
        subject_name: str = None,
        subject_type: str = None,
        unit: str = None,
        used: float = None,
        window_alignment: str = None,
    ):
        # The quota limit for the current rule. The unit of measurement is the same as the unit field.
        self.limit = limit
        # The name of the consumer.
        self.name = name
        # The multiplier for the custom period.
        self.period_multiplier = period_multiplier
        # The type of the quota period. Valid values: day, week, and month.
        self.period_type = period_type
        # The ID of the quota rule.
        self.rule_id = rule_id
        # The ID of the subject to which the quota belongs.
        self.subject_id = subject_id
        # The name of the subject to which the quota belongs.
        self.subject_name = subject_name
        # The type of the quota subject. Valid values: consumer and consumer_group.
        self.subject_type = subject_type
        # The unit of measurement for the quota.
        self.unit = unit
        # The used quota within the current period for the rule. The unit of measurement is the same as the unit field.
        self.used = used
        # The alignment method for the period window. Valid values: calendar for natural periods and epoch for custom base periods.
        self.window_alignment = window_alignment

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.limit is not None:
            result['limit'] = self.limit

        if self.name is not None:
            result['name'] = self.name

        if self.period_multiplier is not None:
            result['periodMultiplier'] = self.period_multiplier

        if self.period_type is not None:
            result['periodType'] = self.period_type

        if self.rule_id is not None:
            result['ruleId'] = self.rule_id

        if self.subject_id is not None:
            result['subjectId'] = self.subject_id

        if self.subject_name is not None:
            result['subjectName'] = self.subject_name

        if self.subject_type is not None:
            result['subjectType'] = self.subject_type

        if self.unit is not None:
            result['unit'] = self.unit

        if self.used is not None:
            result['used'] = self.used

        if self.window_alignment is not None:
            result['windowAlignment'] = self.window_alignment

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('limit') is not None:
            self.limit = m.get('limit')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('periodMultiplier') is not None:
            self.period_multiplier = m.get('periodMultiplier')

        if m.get('periodType') is not None:
            self.period_type = m.get('periodType')

        if m.get('ruleId') is not None:
            self.rule_id = m.get('ruleId')

        if m.get('subjectId') is not None:
            self.subject_id = m.get('subjectId')

        if m.get('subjectName') is not None:
            self.subject_name = m.get('subjectName')

        if m.get('subjectType') is not None:
            self.subject_type = m.get('subjectType')

        if m.get('unit') is not None:
            self.unit = m.get('unit')

        if m.get('used') is not None:
            self.used = m.get('used')

        if m.get('windowAlignment') is not None:
            self.window_alignment = m.get('windowAlignment')

        return self

class GetConsumerAccessOverviewResponseBodyDataModelTpmLimits(DaraModel):
    def __init__(
        self,
        consumer_groups: List[main_models.GetConsumerAccessOverviewResponseBodyDataModelTpmLimitsConsumerGroups] = None,
        consumer_tpm: int = None,
        effective_tpm: int = None,
        global_tpm: int = None,
        model_id: str = None,
    ):
        # The groups to which the consumer currently belongs and that have configured limits for the model.
        self.consumer_groups = consumer_groups
        # The maximum number of tokens per minute that the current consumer can use for the model. Returned only when a rule is configured for the consumer.
        self.consumer_tpm = consumer_tpm
        # The lowest tokens per minute limit among individual and effective group rules. The global model limit applies separately.
        self.effective_tpm = effective_tpm
        # The maximum number of tokens per minute shared by all consumers for the model within the instance. Returned only when a global limit is configured for the model.
        self.global_tpm = global_tpm
        # The physical model card ID starting with msc- or the logical model ID starting with vm-.
        self.model_id = model_id

    def validate(self):
        if self.consumer_groups:
            for v1 in self.consumer_groups:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['consumerGroups'] = []
        if self.consumer_groups is not None:
            for k1 in self.consumer_groups:
                result['consumerGroups'].append(k1.to_map() if k1 else None)

        if self.consumer_tpm is not None:
            result['consumerTpm'] = self.consumer_tpm

        if self.effective_tpm is not None:
            result['effectiveTpm'] = self.effective_tpm

        if self.global_tpm is not None:
            result['globalTpm'] = self.global_tpm

        if self.model_id is not None:
            result['modelId'] = self.model_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.consumer_groups = []
        if m.get('consumerGroups') is not None:
            for k1 in m.get('consumerGroups'):
                temp_model = main_models.GetConsumerAccessOverviewResponseBodyDataModelTpmLimitsConsumerGroups()
                self.consumer_groups.append(temp_model.from_map(k1))

        if m.get('consumerTpm') is not None:
            self.consumer_tpm = m.get('consumerTpm')

        if m.get('effectiveTpm') is not None:
            self.effective_tpm = m.get('effectiveTpm')

        if m.get('globalTpm') is not None:
            self.global_tpm = m.get('globalTpm')

        if m.get('modelId') is not None:
            self.model_id = m.get('modelId')

        return self

class GetConsumerAccessOverviewResponseBodyDataModelTpmLimitsConsumerGroups(DaraModel):
    def __init__(
        self,
        consumer_group_id: str = None,
        name: str = None,
        tpm: int = None,
    ):
        # The stable consumer group ID corresponding to the inherited rule.
        self.consumer_group_id = consumer_group_id
        # The current name of the consumer group.
        self.name = name
        # The maximum number of tokens per minute for each member of the group on this model.
        self.tpm = tpm

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.consumer_group_id is not None:
            result['consumerGroupId'] = self.consumer_group_id

        if self.name is not None:
            result['name'] = self.name

        if self.tpm is not None:
            result['tpm'] = self.tpm

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('consumerGroupId') is not None:
            self.consumer_group_id = m.get('consumerGroupId')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('tpm') is not None:
            self.tpm = m.get('tpm')

        return self

class GetConsumerAccessOverviewResponseBodyDataModelRpmLimits(DaraModel):
    def __init__(
        self,
        consumer_groups: List[main_models.GetConsumerAccessOverviewResponseBodyDataModelRpmLimitsConsumerGroups] = None,
        consumer_rpm: int = None,
        effective_rpm: int = None,
        global_rpm: int = None,
        model_id: str = None,
    ):
        # The groups to which the consumer currently belongs and that have configured limits for the model.
        self.consumer_groups = consumer_groups
        # The maximum requests per minute for the current consumer using this model. This field is returned only when a rule is configured for this consumer.
        self.consumer_rpm = consumer_rpm
        # The lowest requests per minute limit among individual and effective group rules. The global model limit applies separately.
        self.effective_rpm = effective_rpm
        # The maximum requests per minute shared by all consumers for this model within the instance. This field is returned only when a global model limit is configured.
        self.global_rpm = global_rpm
        # The actual model card ID (starting with mc- or msc-) or the logical model ID (starting with vm-).
        self.model_id = model_id

    def validate(self):
        if self.consumer_groups:
            for v1 in self.consumer_groups:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['consumerGroups'] = []
        if self.consumer_groups is not None:
            for k1 in self.consumer_groups:
                result['consumerGroups'].append(k1.to_map() if k1 else None)

        if self.consumer_rpm is not None:
            result['consumerRpm'] = self.consumer_rpm

        if self.effective_rpm is not None:
            result['effectiveRpm'] = self.effective_rpm

        if self.global_rpm is not None:
            result['globalRpm'] = self.global_rpm

        if self.model_id is not None:
            result['modelId'] = self.model_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.consumer_groups = []
        if m.get('consumerGroups') is not None:
            for k1 in m.get('consumerGroups'):
                temp_model = main_models.GetConsumerAccessOverviewResponseBodyDataModelRpmLimitsConsumerGroups()
                self.consumer_groups.append(temp_model.from_map(k1))

        if m.get('consumerRpm') is not None:
            self.consumer_rpm = m.get('consumerRpm')

        if m.get('effectiveRpm') is not None:
            self.effective_rpm = m.get('effectiveRpm')

        if m.get('globalRpm') is not None:
            self.global_rpm = m.get('globalRpm')

        if m.get('modelId') is not None:
            self.model_id = m.get('modelId')

        return self

class GetConsumerAccessOverviewResponseBodyDataModelRpmLimitsConsumerGroups(DaraModel):
    def __init__(
        self,
        consumer_group_id: str = None,
        name: str = None,
        rpm: int = None,
    ):
        # The stable consumer group ID corresponding to the inherited rule.
        self.consumer_group_id = consumer_group_id
        # The current name of the consumer group.
        self.name = name
        # The maximum requests per minute for each member of the group on this model.
        self.rpm = rpm

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.consumer_group_id is not None:
            result['consumerGroupId'] = self.consumer_group_id

        if self.name is not None:
            result['name'] = self.name

        if self.rpm is not None:
            result['rpm'] = self.rpm

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('consumerGroupId') is not None:
            self.consumer_group_id = m.get('consumerGroupId')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('rpm') is not None:
            self.rpm = m.get('rpm')

        return self

class GetConsumerAccessOverviewResponseBodyDataImpacts(DaraModel):
    def __init__(
        self,
        authorization_counts: main_models.GetConsumerAccessOverviewResponseBodyDataImpactsAuthorizationCounts = None,
        gateway: main_models.GetConsumerAccessOverviewResponseBodyDataImpactsGateway = None,
        resources: List[str] = None,
    ):
        # The number of authorization configurations grouped by resource type.
        self.authorization_counts = authorization_counts
        # The identifier and name of the gateway in the current context.
        self.gateway = gateway
        # The collection of resources for which the consumer is authorized.
        self.resources = resources

    def validate(self):
        if self.authorization_counts:
            self.authorization_counts.validate()
        if self.gateway:
            self.gateway.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.authorization_counts is not None:
            result['authorizationCounts'] = self.authorization_counts.to_map()

        if self.gateway is not None:
            result['gateway'] = self.gateway.to_map()

        if self.resources is not None:
            result['resources'] = self.resources

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('authorizationCounts') is not None:
            temp_model = main_models.GetConsumerAccessOverviewResponseBodyDataImpactsAuthorizationCounts()
            self.authorization_counts = temp_model.from_map(m.get('authorizationCounts'))

        if m.get('gateway') is not None:
            temp_model = main_models.GetConsumerAccessOverviewResponseBodyDataImpactsGateway()
            self.gateway = temp_model.from_map(m.get('gateway'))

        if m.get('resources') is not None:
            self.resources = m.get('resources')

        return self

class GetConsumerAccessOverviewResponseBodyDataImpactsGateway(DaraModel):
    def __init__(
        self,
        gateway_id: str = None,
        name: str = None,
    ):
        # The ID of the AI gateway instance to which the resource belongs.
        self.gateway_id = gateway_id
        # The name of the consumer.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.gateway_id is not None:
            result['gatewayId'] = self.gateway_id

        if self.name is not None:
            result['name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('gatewayId') is not None:
            self.gateway_id = m.get('gatewayId')

        if m.get('name') is not None:
            self.name = m.get('name')

        return self

class GetConsumerAccessOverviewResponseBodyDataImpactsAuthorizationCounts(DaraModel):
    def __init__(
        self,
        agent_apis: int = None,
        mcp_servers: int = None,
        model_apis: int = None,
    ):
        # The number of agent APIs with configured authorizations.
        self.agent_apis = agent_apis
        # The number of MCP servers with configured authorizations.
        self.mcp_servers = mcp_servers
        # The number of model APIs with configured authorizations.
        self.model_apis = model_apis

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_apis is not None:
            result['agentApis'] = self.agent_apis

        if self.mcp_servers is not None:
            result['mcpServers'] = self.mcp_servers

        if self.model_apis is not None:
            result['modelApis'] = self.model_apis

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentApis') is not None:
            self.agent_apis = m.get('agentApis')

        if m.get('mcpServers') is not None:
            self.mcp_servers = m.get('mcpServers')

        if m.get('modelApis') is not None:
            self.model_apis = m.get('modelApis')

        return self

class GetConsumerAccessOverviewResponseBodyDataGateway(DaraModel):
    def __init__(
        self,
        gateway_id: str = None,
        name: str = None,
    ):
        # The ID of the AI gateway instance to which the resource belongs.
        self.gateway_id = gateway_id
        # The name of the consumer.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.gateway_id is not None:
            result['gatewayId'] = self.gateway_id

        if self.name is not None:
            result['name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('gatewayId') is not None:
            self.gateway_id = m.get('gatewayId')

        if m.get('name') is not None:
            self.name = m.get('name')

        return self

