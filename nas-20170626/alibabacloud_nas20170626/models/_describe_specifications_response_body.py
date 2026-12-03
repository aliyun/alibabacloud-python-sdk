# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_nas20170626 import models as main_models
from darabonba.model import DaraModel

class DescribeSpecificationsResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        specifications: main_models.DescribeSpecificationsResponseBodySpecifications = None,
    ):
        # The request ID.
        self.request_id = request_id
        # The collection of available specification configurations.
        self.specifications = specifications

    def validate(self):
        if self.specifications:
            self.specifications.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.specifications is not None:
            result['Specifications'] = self.specifications.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Specifications') is not None:
            temp_model = main_models.DescribeSpecificationsResponseBodySpecifications()
            self.specifications = temp_model.from_map(m.get('Specifications'))

        return self

class DescribeSpecificationsResponseBodySpecifications(DaraModel):
    def __init__(
        self,
        specification: main_models.DescribeSpecificationsResponseBodySpecificationsSpecification = None,
    ):
        self.specification = specification

    def validate(self):
        if self.specification:
            self.specification.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.specification is not None:
            result['Specification'] = self.specification.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Specification') is not None:
            temp_model = main_models.DescribeSpecificationsResponseBodySpecificationsSpecification()
            self.specification = temp_model.from_map(m.get('Specification'))

        return self

class DescribeSpecificationsResponseBodySpecificationsSpecification(DaraModel):
    def __init__(
        self,
        specification: List[main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecification] = None,
    ):
        self.specification = specification

    def validate(self):
        if self.specification:
            for v1 in self.specification:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Specification'] = []
        if self.specification is not None:
            for k1 in self.specification:
                result['Specification'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.specification = []
        if m.get('Specification') is not None:
            for k1 in m.get('Specification'):
                temp_model = main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecification()
                self.specification.append(temp_model.from_map(k1))

        return self

class DescribeSpecificationsResponseBodySpecificationsSpecificationSpecification(DaraModel):
    def __init__(
        self,
        invisible: main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationInvisible = None,
        key: main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationKey = None,
        name: str = None,
        override: main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationOverride = None,
        relation: main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationRelation = None,
        value: main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationValue = None,
    ):
        self.invisible = invisible
        self.key = key
        self.name = name
        self.override = override
        self.relation = relation
        self.value = value

    def validate(self):
        if self.invisible:
            self.invisible.validate()
        if self.key:
            self.key.validate()
        if self.override:
            self.override.validate()
        if self.relation:
            self.relation.validate()
        if self.value:
            self.value.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.invisible is not None:
            result['Invisible'] = self.invisible.to_map()

        if self.key is not None:
            result['Key'] = self.key.to_map()

        if self.name is not None:
            result['Name'] = self.name

        if self.override is not None:
            result['Override'] = self.override.to_map()

        if self.relation is not None:
            result['Relation'] = self.relation.to_map()

        if self.value is not None:
            result['Value'] = self.value.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Invisible') is not None:
            temp_model = main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationInvisible()
            self.invisible = temp_model.from_map(m.get('Invisible'))

        if m.get('Key') is not None:
            temp_model = main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationKey()
            self.key = temp_model.from_map(m.get('Key'))

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Override') is not None:
            temp_model = main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationOverride()
            self.override = temp_model.from_map(m.get('Override'))

        if m.get('Relation') is not None:
            temp_model = main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationRelation()
            self.relation = temp_model.from_map(m.get('Relation'))

        if m.get('Value') is not None:
            temp_model = main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationValue()
            self.value = temp_model.from_map(m.get('Value'))

        return self

class DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationValue(DaraModel):
    def __init__(
        self,
        definition: main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationValueDefinition = None,
        name: str = None,
        option: main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationValueOption = None,
    ):
        self.definition = definition
        self.name = name
        self.option = option

    def validate(self):
        if self.definition:
            self.definition.validate()
        if self.option:
            self.option.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.definition is not None:
            result['Definition'] = self.definition.to_map()

        if self.name is not None:
            result['Name'] = self.name

        if self.option is not None:
            result['Option'] = self.option.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Definition') is not None:
            temp_model = main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationValueDefinition()
            self.definition = temp_model.from_map(m.get('Definition'))

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Option') is not None:
            temp_model = main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationValueOption()
            self.option = temp_model.from_map(m.get('Option'))

        return self

class DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationValueOption(DaraModel):
    def __init__(
        self,
        option: List[str] = None,
    ):
        self.option = option

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.option is not None:
            result['Option'] = self.option

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Option') is not None:
            self.option = m.get('Option')

        return self

class DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationValueDefinition(DaraModel):
    def __init__(
        self,
        definition: List[main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationValueDefinitionDefinition] = None,
    ):
        self.definition = definition

    def validate(self):
        if self.definition:
            for v1 in self.definition:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Definition'] = []
        if self.definition is not None:
            for k1 in self.definition:
                result['Definition'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.definition = []
        if m.get('Definition') is not None:
            for k1 in m.get('Definition'):
                temp_model = main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationValueDefinitionDefinition()
                self.definition.append(temp_model.from_map(k1))

        return self

class DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationValueDefinitionDefinition(DaraModel):
    def __init__(
        self,
        option_name: str = None,
        parameter: main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationValueDefinitionDefinitionParameter = None,
    ):
        self.option_name = option_name
        self.parameter = parameter

    def validate(self):
        if self.parameter:
            self.parameter.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.option_name is not None:
            result['OptionName'] = self.option_name

        if self.parameter is not None:
            result['Parameter'] = self.parameter.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OptionName') is not None:
            self.option_name = m.get('OptionName')

        if m.get('Parameter') is not None:
            temp_model = main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationValueDefinitionDefinitionParameter()
            self.parameter = temp_model.from_map(m.get('Parameter'))

        return self

class DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationValueDefinitionDefinitionParameter(DaraModel):
    def __init__(
        self,
        parameter: List[main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationValueDefinitionDefinitionParameterParameter] = None,
    ):
        self.parameter = parameter

    def validate(self):
        if self.parameter:
            for v1 in self.parameter:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Parameter'] = []
        if self.parameter is not None:
            for k1 in self.parameter:
                result['Parameter'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.parameter = []
        if m.get('Parameter') is not None:
            for k1 in m.get('Parameter'):
                temp_model = main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationValueDefinitionDefinitionParameterParameter()
                self.parameter.append(temp_model.from_map(k1))

        return self

class DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationValueDefinitionDefinitionParameterParameter(DaraModel):
    def __init__(
        self,
        parameter_name: str = None,
        value: int = None,
    ):
        self.parameter_name = parameter_name
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.parameter_name is not None:
            result['ParameterName'] = self.parameter_name

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ParameterName') is not None:
            self.parameter_name = m.get('ParameterName')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationRelation(DaraModel):
    def __init__(
        self,
        relation: List[main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationRelationRelation] = None,
    ):
        self.relation = relation

    def validate(self):
        if self.relation:
            for v1 in self.relation:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Relation'] = []
        if self.relation is not None:
            for k1 in self.relation:
                result['Relation'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.relation = []
        if m.get('Relation') is not None:
            for k1 in m.get('Relation'):
                temp_model = main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationRelationRelation()
                self.relation.append(temp_model.from_map(k1))

        return self

class DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationRelationRelation(DaraModel):
    def __init__(
        self,
        relation_name: str = None,
        relation_ship: main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationRelationRelationRelationShip = None,
    ):
        self.relation_name = relation_name
        self.relation_ship = relation_ship

    def validate(self):
        if self.relation_ship:
            self.relation_ship.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.relation_name is not None:
            result['RelationName'] = self.relation_name

        if self.relation_ship is not None:
            result['RelationShip'] = self.relation_ship.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RelationName') is not None:
            self.relation_name = m.get('RelationName')

        if m.get('RelationShip') is not None:
            temp_model = main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationRelationRelationRelationShip()
            self.relation_ship = temp_model.from_map(m.get('RelationShip'))

        return self

class DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationRelationRelationRelationShip(DaraModel):
    def __init__(
        self,
        relation_ship: List[main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationRelationRelationRelationShipRelationShip] = None,
    ):
        self.relation_ship = relation_ship

    def validate(self):
        if self.relation_ship:
            for v1 in self.relation_ship:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['RelationShip'] = []
        if self.relation_ship is not None:
            for k1 in self.relation_ship:
                result['RelationShip'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.relation_ship = []
        if m.get('RelationShip') is not None:
            for k1 in m.get('RelationShip'):
                temp_model = main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationRelationRelationRelationShipRelationShip()
                self.relation_ship.append(temp_model.from_map(k1))

        return self

class DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationRelationRelationRelationShipRelationShip(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationRelationRelationRelationShipRelationShipValue = None,
    ):
        self.key = key
        self.value = value

    def validate(self):
        if self.value:
            self.value.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            temp_model = main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationRelationRelationRelationShipRelationShipValue()
            self.value = temp_model.from_map(m.get('Value'))

        return self

class DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationRelationRelationRelationShipRelationShipValue(DaraModel):
    def __init__(
        self,
        value: List[str] = None,
    ):
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationOverride(DaraModel):
    def __init__(
        self,
        override: List[main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationOverrideOverride] = None,
    ):
        self.override = override

    def validate(self):
        if self.override:
            for v1 in self.override:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Override'] = []
        if self.override is not None:
            for k1 in self.override:
                result['Override'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.override = []
        if m.get('Override') is not None:
            for k1 in m.get('Override'):
                temp_model = main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationOverrideOverride()
                self.override.append(temp_model.from_map(k1))

        return self

class DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationOverrideOverride(DaraModel):
    def __init__(
        self,
        condition: main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationOverrideOverrideCondition = None,
        option: main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationOverrideOverrideOption = None,
    ):
        self.condition = condition
        self.option = option

    def validate(self):
        if self.condition:
            self.condition.validate()
        if self.option:
            self.option.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.condition is not None:
            result['Condition'] = self.condition.to_map()

        if self.option is not None:
            result['Option'] = self.option.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Condition') is not None:
            temp_model = main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationOverrideOverrideCondition()
            self.condition = temp_model.from_map(m.get('Condition'))

        if m.get('Option') is not None:
            temp_model = main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationOverrideOverrideOption()
            self.option = temp_model.from_map(m.get('Option'))

        return self

class DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationOverrideOverrideOption(DaraModel):
    def __init__(
        self,
        option: List[str] = None,
    ):
        self.option = option

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.option is not None:
            result['Option'] = self.option

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Option') is not None:
            self.option = m.get('Option')

        return self

class DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationOverrideOverrideCondition(DaraModel):
    def __init__(
        self,
        condition: List[main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationOverrideOverrideConditionCondition] = None,
    ):
        self.condition = condition

    def validate(self):
        if self.condition:
            for v1 in self.condition:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Condition'] = []
        if self.condition is not None:
            for k1 in self.condition:
                result['Condition'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.condition = []
        if m.get('Condition') is not None:
            for k1 in m.get('Condition'):
                temp_model = main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationOverrideOverrideConditionCondition()
                self.condition.append(temp_model.from_map(k1))

        return self

class DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationOverrideOverrideConditionCondition(DaraModel):
    def __init__(
        self,
        condition_name: str = None,
        condition_option: str = None,
    ):
        self.condition_name = condition_name
        self.condition_option = condition_option

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.condition_name is not None:
            result['ConditionName'] = self.condition_name

        if self.condition_option is not None:
            result['ConditionOption'] = self.condition_option

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConditionName') is not None:
            self.condition_name = m.get('ConditionName')

        if m.get('ConditionOption') is not None:
            self.condition_option = m.get('ConditionOption')

        return self

class DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationKey(DaraModel):
    def __init__(
        self,
        name: str = None,
        option: main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationKeyOption = None,
    ):
        self.name = name
        self.option = option

    def validate(self):
        if self.option:
            self.option.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['Name'] = self.name

        if self.option is not None:
            result['Option'] = self.option.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Option') is not None:
            temp_model = main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationKeyOption()
            self.option = temp_model.from_map(m.get('Option'))

        return self

class DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationKeyOption(DaraModel):
    def __init__(
        self,
        option: List[str] = None,
    ):
        self.option = option

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.option is not None:
            result['Option'] = self.option

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Option') is not None:
            self.option = m.get('Option')

        return self

class DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationInvisible(DaraModel):
    def __init__(
        self,
        invisible: List[main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationInvisibleInvisible] = None,
    ):
        self.invisible = invisible

    def validate(self):
        if self.invisible:
            for v1 in self.invisible:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Invisible'] = []
        if self.invisible is not None:
            for k1 in self.invisible:
                result['Invisible'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.invisible = []
        if m.get('Invisible') is not None:
            for k1 in m.get('Invisible'):
                temp_model = main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationInvisibleInvisible()
                self.invisible.append(temp_model.from_map(k1))

        return self

class DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationInvisibleInvisible(DaraModel):
    def __init__(
        self,
        condition: main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationInvisibleInvisibleCondition = None,
    ):
        self.condition = condition

    def validate(self):
        if self.condition:
            self.condition.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.condition is not None:
            result['Condition'] = self.condition.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Condition') is not None:
            temp_model = main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationInvisibleInvisibleCondition()
            self.condition = temp_model.from_map(m.get('Condition'))

        return self

class DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationInvisibleInvisibleCondition(DaraModel):
    def __init__(
        self,
        condition: List[main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationInvisibleInvisibleConditionCondition] = None,
    ):
        self.condition = condition

    def validate(self):
        if self.condition:
            for v1 in self.condition:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Condition'] = []
        if self.condition is not None:
            for k1 in self.condition:
                result['Condition'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.condition = []
        if m.get('Condition') is not None:
            for k1 in m.get('Condition'):
                temp_model = main_models.DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationInvisibleInvisibleConditionCondition()
                self.condition.append(temp_model.from_map(k1))

        return self

class DescribeSpecificationsResponseBodySpecificationsSpecificationSpecificationInvisibleInvisibleConditionCondition(DaraModel):
    def __init__(
        self,
        condition_name: str = None,
        condition_option: str = None,
    ):
        self.condition_name = condition_name
        self.condition_option = condition_option

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.condition_name is not None:
            result['ConditionName'] = self.condition_name

        if self.condition_option is not None:
            result['ConditionOption'] = self.condition_option

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConditionName') is not None:
            self.condition_name = m.get('ConditionName')

        if m.get('ConditionOption') is not None:
            self.condition_option = m.get('ConditionOption')

        return self

