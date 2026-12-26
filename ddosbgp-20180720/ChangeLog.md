2026-12-26 Version: 3.2.1
- Update API DescribeAssetGroup: add request parameters PageNo.
- Update API DescribeAssetGroup: add request parameters PageSize.
- Update API DescribeAssetGroupToInstance: add request parameters PageNo.
- Update API DescribeAssetGroupToInstance: add request parameters PageSize.
- Update API DescribeInstanceList: add response parameters Body.InstanceList.$.AgenticSpec.


2026-10-30 Version: 3.2.0
- Support API MoveIp.


2026-09-20 Version: 3.1.3
- Update API DescribeNetworkLayerIntercepts: add request parameters InterceptModule.
- Update API ListPolicyAttachment: add response parameters Body.AttachmentList.$.Status.


2026-03-18 Version: 3.0.0
- Delete API ConfigSchedruleOnDemand.
- Delete API CreateSchedruleOnDemand.
- Delete API DeleteSchedruleOnDemand.
- Delete API DescribeOnDemandDdosEvent.
- Delete API DescribeOnDemandInstanceStatus.
- Delete API QuerySchedruleOnDemand.
- Delete API SetInstanceModeOnDemand.
- Update API AttachToPolicy: add request parameters PortVersion.
- Update API AttachToPolicy: add request parameters IpPortProtocolList.$.PortRange.
- Update API CreatePolicy: add request parameters PortVersion.
- Update API DetachFromPolicy: add request parameters PortVersion.
- Update API DetachFromPolicy: add request parameters IpPortProtocolList.$.PortRange.
- Update API ListPolicy: add response parameters Body.PolicyList.$.Content.PortVersion.
- Update API ListPolicy: add response parameters Body.PolicyList.$.Content.L4RuleList.$.ConditionList.$.Content.
- Update API ListPolicy: add response parameters Body.PolicyList.$.Content.L4RuleList.$.ConditionList.$.Encode.
- Update API ListPolicy: add response parameters Body.PolicyList.$.Content.L4RuleList.$.ConditionList.$.Offset.
- Update API ListPolicy: add response parameters Body.PolicyList.$.Content.L4RuleList.$.ConditionList.$.Pattern.
- Update API ListPolicyAttachment: add request parameters PortVersion.
- Update API ListPolicyAttachment: add request parameters IpPortProtocolList.$.PortRange.
- Update API ListPolicyAttachment: add response parameters Body.AttachmentList.$.PortRange.
- Update API ModifyPolicy: add request parameters PortVersion.
- Update API ModifyPolicy: add request parameters Content.L4RuleList.$.ConditionList.$.Content.
- Update API ModifyPolicy: add request parameters Content.L4RuleList.$.ConditionList.$.Encode.
- Update API ModifyPolicy: add request parameters Content.L4RuleList.$.ConditionList.$.Offset.
- Update API ModifyPolicy: add request parameters Content.L4RuleList.$.ConditionList.$.Pattern.
- Update API ModifyPolicyContent: add request parameters PortVersion.
- Update API ModifyPolicyContent: add request parameters Content.L4RuleList.$.ConditionList.$.Content.
- Update API ModifyPolicyContent: add request parameters Content.L4RuleList.$.ConditionList.$.Encode.
- Update API ModifyPolicyContent: add request parameters Content.L4RuleList.$.ConditionList.$.Offset.
- Update API ModifyPolicyContent: add request parameters Content.L4RuleList.$.ConditionList.$.Pattern.


2025-01-15 Version: 2.8.2
- Update API DescribeDdosOriginInstanceBill: update response param.
- Update API DescribeInstanceList: update response param.


2024-12-12 Version: 2.8.1
- Update API DescribeInstanceList: update response param.


2024-12-11 Version: 2.8.0
- Support API MoveResourceGroup.


2024-11-15 Version: 2.7.4
- Update API DescribeInstanceList: update response param.
- Update API DescribeOpEntities: add param OpAction.


2024-11-13 Version: 2.7.3
- Update API DescribeDdosOriginInstanceBill: update param Type.
- Update API DescribeDdosOriginInstanceBill: update response param.
- Update API DescribeInstanceSpecs: update response param.


2024-08-21 Version: 2.7.2
- Update API DescribeDdosOriginInstanceBill: update response param.


2024-08-13 Version: 2.7.1
- Update API ListPolicy: add param ProductType.
- Update API ListPolicy: update param Type.
- Update API ListPolicy: update response param.
- Update API ListPolicyAttachment: update response param.


2024-06-25 Version: 2.7.0
- Support API AttachToPolicy.


2024-06-21 Version: 2.6.0
- Support API CreatePolicy.
- Support API DeletePolicy.
- Support API DetachFromPolicy.
- Support API ListPolicy.
- Support API ListPolicyAttachment.
- Support API ModifyPolicy.
- Support API ModifyPolicyContent.
- Update API AttachAssetGroupToInstance: delete param SourceIp.
- Update API DescribeAssetGroup: delete param SourceIp.
- Update API DescribeAssetGroupToInstance: delete param SourceIp.
- Update API DettachAssetGroupToInstance: delete param SourceIp.


2024-05-15 Version: 2.5.0
- Support API AddRdMemberList.
- Support API DeleteRdMemberList.
- Support API DescribeRdMemberList.
- Support API DescribeRdStatus.
- Update API DescribePackIpList: update response param.


2024-04-09 Version: 2.4.0
- Support API AddRdMemberList.
- Support API DeleteRdMemberList.
- Support API DescribeRdMemberList.
- Support API DescribeRdStatus.


2024-03-27 Version: 2.3.0
- Support API AttachAssetGroupToInstance.
- Support API DescribeAssetGroup.
- Support API DescribeAssetGroupToInstance.
- Support API DescribeDdosOriginInstanceBill.
- Support API DettachAssetGroupToInstance.
- Support API ReleaseDdosOriginInstance.
- Update API DescribeInstanceList: update response param.
- Update API DescribeInstanceSpecs: update response param.
- Update API DescribePackIpList: update response param.


2024-02-28 Version: 2.2.0
- Support API AttachAssetGroupToInstance.
- Support API DescribeAssetGroup.
- Support API DescribeAssetGroupToInstance.
- Support API DettachAssetGroupToInstance.
- Update API DescribeInstanceList: update response param.
- Update API DescribeInstanceSpecs: update response param.
- Update API DescribePackIpList: update response param.


2024-02-21 Version: 2.1.0
- Support API AttachAssetGroupToInstance.
- Support API DescribeAssetGroup.
- Support API DescribeAssetGroupToInstance.
- Support API DettachAssetGroupToInstance.
- Update API DescribeInstanceList: update response param.
- Update API DescribeInstanceSpecs: update response param.


2023-08-11 Version: 2.0.2
- Generated python 2018-07-20 for ddosbgp.

2021-05-06 Version: 1.0.2
- Generated python 2018-07-20 for ddosbgp.

2021-03-31 Version: 2.0.1
- Generated python 2018-07-20 for ddosbgp.

2020-12-30 Version: 2.0.0
- AMP Version Change.

2020-12-21 Version: 1.0.1
- Generated python 2018-07-20 for ddosbgp.

2020-11-26 Version: 1.0.0
- Generated python 2018-07-20 for ddosbgp.

