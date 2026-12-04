# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class GetAttackPathEventDetailResponseBody(DaraModel):
    def __init__(
        self,
        attack_path_event: main_models.GetAttackPathEventDetailResponseBodyAttackPathEvent = None,
        request_id: str = None,
    ):
        # The attack path event details.
        self.attack_path_event = attack_path_event
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.attack_path_event:
            self.attack_path_event.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attack_path_event is not None:
            result['AttackPathEvent'] = self.attack_path_event.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AttackPathEvent') is not None:
            temp_model = main_models.GetAttackPathEventDetailResponseBodyAttackPathEvent()
            self.attack_path_event = temp_model.from_map(m.get('AttackPathEvent'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetAttackPathEventDetailResponseBodyAttackPathEvent(DaraModel):
    def __init__(
        self,
        dst_asset: main_models.GetAttackPathEventDetailResponseBodyAttackPathEventDstAsset = None,
        first_time: int = None,
        last_time: int = None,
        path_detail_desc: str = None,
        path_event_edge_list: List[main_models.GetAttackPathEventDetailResponseBodyAttackPathEventPathEventEdgeList] = None,
        path_event_node_list: List[main_models.GetAttackPathEventDetailResponseBodyAttackPathEventPathEventNodeList] = None,
        path_interpretation_status: str = None,
        path_interpretation_url: str = None,
        path_name: str = None,
        path_name_desc: str = None,
        path_type: str = None,
        path_type_desc: str = None,
        risk_level: str = None,
        src_asset: main_models.GetAttackPathEventDetailResponseBodyAttackPathEventSrcAsset = None,
    ):
        # The destination asset.
        self.dst_asset = dst_asset
        # The timestamp when the event first occurred. Unit: milliseconds.
        self.first_time = first_time
        # The timestamp when the event was last detected. Unit: milliseconds.
        self.last_time = last_time
        # The description of the path details.
        self.path_detail_desc = path_detail_desc
        # The list of path event edges.
        self.path_event_edge_list = path_event_edge_list
        # The list of path nodes.
        self.path_event_node_list = path_event_node_list
        # The generation status of the attack path interpretation result.
        self.path_interpretation_status = path_interpretation_status
        # The URL to access the attack path interpretation result.
        self.path_interpretation_url = path_interpretation_url
        # The path name.
        self.path_name = path_name
        # The description of the path name.
        self.path_name_desc = path_name_desc
        # The path type.
        self.path_type = path_type
        # The description of the path type.
        self.path_type_desc = path_type_desc
        # The risk level.
        self.risk_level = risk_level
        # The source asset.
        self.src_asset = src_asset

    def validate(self):
        if self.dst_asset:
            self.dst_asset.validate()
        if self.path_event_edge_list:
            for v1 in self.path_event_edge_list:
                 if v1:
                    v1.validate()
        if self.path_event_node_list:
            for v1 in self.path_event_node_list:
                 if v1:
                    v1.validate()
        if self.src_asset:
            self.src_asset.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dst_asset is not None:
            result['DstAsset'] = self.dst_asset.to_map()

        if self.first_time is not None:
            result['FirstTime'] = self.first_time

        if self.last_time is not None:
            result['LastTime'] = self.last_time

        if self.path_detail_desc is not None:
            result['PathDetailDesc'] = self.path_detail_desc

        result['PathEventEdgeList'] = []
        if self.path_event_edge_list is not None:
            for k1 in self.path_event_edge_list:
                result['PathEventEdgeList'].append(k1.to_map() if k1 else None)

        result['PathEventNodeList'] = []
        if self.path_event_node_list is not None:
            for k1 in self.path_event_node_list:
                result['PathEventNodeList'].append(k1.to_map() if k1 else None)

        if self.path_interpretation_status is not None:
            result['PathInterpretationStatus'] = self.path_interpretation_status

        if self.path_interpretation_url is not None:
            result['PathInterpretationUrl'] = self.path_interpretation_url

        if self.path_name is not None:
            result['PathName'] = self.path_name

        if self.path_name_desc is not None:
            result['PathNameDesc'] = self.path_name_desc

        if self.path_type is not None:
            result['PathType'] = self.path_type

        if self.path_type_desc is not None:
            result['PathTypeDesc'] = self.path_type_desc

        if self.risk_level is not None:
            result['RiskLevel'] = self.risk_level

        if self.src_asset is not None:
            result['SrcAsset'] = self.src_asset.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DstAsset') is not None:
            temp_model = main_models.GetAttackPathEventDetailResponseBodyAttackPathEventDstAsset()
            self.dst_asset = temp_model.from_map(m.get('DstAsset'))

        if m.get('FirstTime') is not None:
            self.first_time = m.get('FirstTime')

        if m.get('LastTime') is not None:
            self.last_time = m.get('LastTime')

        if m.get('PathDetailDesc') is not None:
            self.path_detail_desc = m.get('PathDetailDesc')

        self.path_event_edge_list = []
        if m.get('PathEventEdgeList') is not None:
            for k1 in m.get('PathEventEdgeList'):
                temp_model = main_models.GetAttackPathEventDetailResponseBodyAttackPathEventPathEventEdgeList()
                self.path_event_edge_list.append(temp_model.from_map(k1))

        self.path_event_node_list = []
        if m.get('PathEventNodeList') is not None:
            for k1 in m.get('PathEventNodeList'):
                temp_model = main_models.GetAttackPathEventDetailResponseBodyAttackPathEventPathEventNodeList()
                self.path_event_node_list.append(temp_model.from_map(k1))

        if m.get('PathInterpretationStatus') is not None:
            self.path_interpretation_status = m.get('PathInterpretationStatus')

        if m.get('PathInterpretationUrl') is not None:
            self.path_interpretation_url = m.get('PathInterpretationUrl')

        if m.get('PathName') is not None:
            self.path_name = m.get('PathName')

        if m.get('PathNameDesc') is not None:
            self.path_name_desc = m.get('PathNameDesc')

        if m.get('PathType') is not None:
            self.path_type = m.get('PathType')

        if m.get('PathTypeDesc') is not None:
            self.path_type_desc = m.get('PathTypeDesc')

        if m.get('RiskLevel') is not None:
            self.risk_level = m.get('RiskLevel')

        if m.get('SrcAsset') is not None:
            temp_model = main_models.GetAttackPathEventDetailResponseBodyAttackPathEventSrcAsset()
            self.src_asset = temp_model.from_map(m.get('SrcAsset'))

        return self

class GetAttackPathEventDetailResponseBodyAttackPathEventSrcAsset(DaraModel):
    def __init__(
        self,
        asset_sub_type: int = None,
        asset_type: int = None,
        instance_id: str = None,
        instance_name: str = None,
        region_id: str = None,
        sensitive_asset_flag: int = None,
        vendor: int = None,
    ):
        # The subtype of the cloud service asset.
        self.asset_sub_type = asset_sub_type
        # The type of the cloud service asset.
        self.asset_type = asset_type
        # The ID of the cloud service asset instance.
        self.instance_id = instance_id
        # The instance name.
        self.instance_name = instance_name
        # The region ID of the cloud service asset instance.
        self.region_id = region_id
        # Indicates whether the asset is a sensitive asset. Valid values:
        # - **0**: Non-sensitive asset.
        # - **1**: Sensitive asset.
        self.sensitive_asset_flag = sensitive_asset_flag
        # The vendor of the cloud service asset.
        self.vendor = vendor

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asset_sub_type is not None:
            result['AssetSubType'] = self.asset_sub_type

        if self.asset_type is not None:
            result['AssetType'] = self.asset_type

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.instance_name is not None:
            result['InstanceName'] = self.instance_name

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.sensitive_asset_flag is not None:
            result['SensitiveAssetFlag'] = self.sensitive_asset_flag

        if self.vendor is not None:
            result['Vendor'] = self.vendor

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssetSubType') is not None:
            self.asset_sub_type = m.get('AssetSubType')

        if m.get('AssetType') is not None:
            self.asset_type = m.get('AssetType')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('InstanceName') is not None:
            self.instance_name = m.get('InstanceName')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('SensitiveAssetFlag') is not None:
            self.sensitive_asset_flag = m.get('SensitiveAssetFlag')

        if m.get('Vendor') is not None:
            self.vendor = m.get('Vendor')

        return self

class GetAttackPathEventDetailResponseBodyAttackPathEventPathEventNodeList(DaraModel):
    def __init__(
        self,
        ai_asset_flag: int = None,
        element_type: str = None,
        node_detail: str = None,
        node_name: str = None,
        node_type: str = None,
        node_uuid: str = None,
        sensitive_asset_flag: int = None,
    ):
        # Indicates whether the asset is an AI asset. Valid values:
        # - **0**: Non-AI asset.
        # - **1**: AI asset.
        self.ai_asset_flag = ai_asset_flag
        # The element type of the node.
        self.element_type = element_type
        # The node details.
        self.node_detail = node_detail
        # The node name.
        self.node_name = node_name
        # The node type.
        self.node_type = node_type
        # The node UUID.
        self.node_uuid = node_uuid
        # Indicates whether the asset is a sensitive asset. Valid values:
        # - **0**: Non-sensitive asset.
        # - **1**: Sensitive asset.
        self.sensitive_asset_flag = sensitive_asset_flag

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ai_asset_flag is not None:
            result['AiAssetFlag'] = self.ai_asset_flag

        if self.element_type is not None:
            result['ElementType'] = self.element_type

        if self.node_detail is not None:
            result['NodeDetail'] = self.node_detail

        if self.node_name is not None:
            result['NodeName'] = self.node_name

        if self.node_type is not None:
            result['NodeType'] = self.node_type

        if self.node_uuid is not None:
            result['NodeUuid'] = self.node_uuid

        if self.sensitive_asset_flag is not None:
            result['SensitiveAssetFlag'] = self.sensitive_asset_flag

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AiAssetFlag') is not None:
            self.ai_asset_flag = m.get('AiAssetFlag')

        if m.get('ElementType') is not None:
            self.element_type = m.get('ElementType')

        if m.get('NodeDetail') is not None:
            self.node_detail = m.get('NodeDetail')

        if m.get('NodeName') is not None:
            self.node_name = m.get('NodeName')

        if m.get('NodeType') is not None:
            self.node_type = m.get('NodeType')

        if m.get('NodeUuid') is not None:
            self.node_uuid = m.get('NodeUuid')

        if m.get('SensitiveAssetFlag') is not None:
            self.sensitive_asset_flag = m.get('SensitiveAssetFlag')

        return self

class GetAttackPathEventDetailResponseBodyAttackPathEventPathEventEdgeList(DaraModel):
    def __init__(
        self,
        edge_id: int = None,
        edge_type: str = None,
        element_type: str = None,
        end_node_uuid: str = None,
        repair_suggestion_display: str = None,
        start_node_uuid: str = None,
    ):
        # The edge ID.
        self.edge_id = edge_id
        # The edge type.
        self.edge_type = edge_type
        # The element type of the edge.
        self.element_type = element_type
        # The UUID of the end node of the edge.
        self.end_node_uuid = end_node_uuid
        # The description of the repair suggestion.
        self.repair_suggestion_display = repair_suggestion_display
        # The UUID of the start node of the edge.
        self.start_node_uuid = start_node_uuid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.edge_id is not None:
            result['EdgeId'] = self.edge_id

        if self.edge_type is not None:
            result['EdgeType'] = self.edge_type

        if self.element_type is not None:
            result['ElementType'] = self.element_type

        if self.end_node_uuid is not None:
            result['EndNodeUuid'] = self.end_node_uuid

        if self.repair_suggestion_display is not None:
            result['RepairSuggestionDisplay'] = self.repair_suggestion_display

        if self.start_node_uuid is not None:
            result['StartNodeUuid'] = self.start_node_uuid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EdgeId') is not None:
            self.edge_id = m.get('EdgeId')

        if m.get('EdgeType') is not None:
            self.edge_type = m.get('EdgeType')

        if m.get('ElementType') is not None:
            self.element_type = m.get('ElementType')

        if m.get('EndNodeUuid') is not None:
            self.end_node_uuid = m.get('EndNodeUuid')

        if m.get('RepairSuggestionDisplay') is not None:
            self.repair_suggestion_display = m.get('RepairSuggestionDisplay')

        if m.get('StartNodeUuid') is not None:
            self.start_node_uuid = m.get('StartNodeUuid')

        return self

class GetAttackPathEventDetailResponseBodyAttackPathEventDstAsset(DaraModel):
    def __init__(
        self,
        asset_sub_type: int = None,
        asset_type: int = None,
        instance_id: str = None,
        instance_name: str = None,
        region_id: str = None,
        sensitive_asset_flag: int = None,
        vendor: int = None,
    ):
        # The subtype of the cloud service asset.
        self.asset_sub_type = asset_sub_type
        # The type of the cloud service asset.
        self.asset_type = asset_type
        # The ID of the cloud service asset instance.
        self.instance_id = instance_id
        # The instance name.
        self.instance_name = instance_name
        # The region ID of the cloud service asset instance.
        self.region_id = region_id
        # Indicates whether the asset is a sensitive asset. Valid values:
        # - **0**: Non-sensitive asset.
        # - **1**: Sensitive asset.
        self.sensitive_asset_flag = sensitive_asset_flag
        # The vendor of the cloud service asset.
        self.vendor = vendor

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asset_sub_type is not None:
            result['AssetSubType'] = self.asset_sub_type

        if self.asset_type is not None:
            result['AssetType'] = self.asset_type

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.instance_name is not None:
            result['InstanceName'] = self.instance_name

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.sensitive_asset_flag is not None:
            result['SensitiveAssetFlag'] = self.sensitive_asset_flag

        if self.vendor is not None:
            result['Vendor'] = self.vendor

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssetSubType') is not None:
            self.asset_sub_type = m.get('AssetSubType')

        if m.get('AssetType') is not None:
            self.asset_type = m.get('AssetType')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('InstanceName') is not None:
            self.instance_name = m.get('InstanceName')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('SensitiveAssetFlag') is not None:
            self.sensitive_asset_flag = m.get('SensitiveAssetFlag')

        if m.get('Vendor') is not None:
            self.vendor = m.get('Vendor')

        return self

