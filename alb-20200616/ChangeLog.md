2026-12-25 Version: 1.4.1
- Update API CreateListener: add request parameters ConnectTimeout.
- Update API CreateServerGroup: add request parameters ConnectionSettings.
- Update API ListListeners: add response parameters Body.Listeners.$.ConnectTimeout.
- Update API ListServerGroups: add response parameters Body.ServerGroups.$.ConnectionSettings.
- Update API UpdateListenerAttribute: add request parameters ConnectTimeout.
- Update API UpdateServerGroupAttribute: add request parameters ConnectionSettings.


2026-12-04 Version: 1.4.0
- Support API UpdateAddressIpVersion.
- Update API UpdateServerGroupAttribute: add request parameters Ipv6Enabled.


2026-05-29 Version: 1.3.2
- Update API CreateLoadBalancer: add request parameters SecurityGroupIds.
- Update API CreateServerGroup: add request parameters IpVersionAffinityMode.
- Update API DeleteLoadBalancer: add request parameters RetainResourceType.
- Update API ListServerGroups: add response parameters Body.ServerGroups.$.IpVersionAffinityMode.
- Update API UpdateLoadBalancerAddressTypeConfig: add request parameters RetainResourceType.
- Update API UpdateLoadBalancerZones: add request parameters RetainResourceType.
- Update API UpdateServerGroupAttribute: add request parameters IpVersionAffinityMode.


2026-05-29 Version: 1.3.2
- Update API CreateLoadBalancer: add request parameters SecurityGroupIds.
- Update API CreateServerGroup: add request parameters IpVersionAffinityMode.
- Update API DeleteLoadBalancer: add request parameters RetainResourceType.
- Update API ListServerGroups: add response parameters Body.ServerGroups.$.IpVersionAffinityMode.
- Update API UpdateLoadBalancerAddressTypeConfig: add request parameters RetainResourceType.
- Update API UpdateLoadBalancerZones: add request parameters RetainResourceType.
- Update API UpdateServerGroupAttribute: add request parameters IpVersionAffinityMode.


2026-01-21 Version: 1.3.1
- Generated python 2020-06-16 for Alb.

2026-01-05 Version: 1.3.0
- Support API DescribeCapacityReservation.
- Support API ModifyCapacityReservation.


2025-10-10 Version: 1.2.10
- Generated python 2020-06-16 for Alb.

2025-06-13 Version: 1.2.9
- Update API CreateAScripts: add request parameters AScripts.$.Position.
- Update API ListLoadBalancers: add response parameters Body.LoadBalancers.$.SecurityGroupIds.


2025-03-05 Version: 1.2.8
- Update API CreateHealthCheckTemplate: add param ResourceGroupId.
- Update API CreateLoadBalancer: update param AddressAllocatedMode.
- Update API GetHealthCheckTemplateAttribute: update response param.
- Update API ListHealthCheckTemplates: add param ResourceGroupId.
- Update API ListHealthCheckTemplates: update response param.


2025-02-11 Version: 1.2.7
- Update API CreateServerGroup: add param Ipv6Enabled.
- Update API ListListeners: update param ListenerIds.
- Update API LoadBalancerJoinSecurityGroup: update param SecurityGroupIds.
- Update API LoadBalancerLeaveSecurityGroup: update param SecurityGroupIds.


2024-12-23 Version: 1.2.6
- Generated python 2020-06-16 for Alb.

2024-12-20 Version: 1.2.5
- Update API CreateListener: update param XForwardedForConfig.
- Update API GetListenerAttribute: update response param.
- Update API ListListeners: update response param.
- Update API UpdateListenerAttribute: update param XForwardedForConfig.


2024-12-11 Version: 1.2.4
- Update API CreateRules: update param Rules.
- Update API CreateRules: update param Rules.
- Update API CreateServerGroup: add param CrossZoneEnabled.
- Update API DeleteRules: update param RuleIds.
- Update API ListServerGroups: update response param.
- Update API UpdateRulesAttribute: update param Rules.
- Update API UpdateRulesAttribute: update param Rules.
- Update API UpdateRulesAttribute: update response param.
- Update API UpdateServerGroupAttribute: add param CrossZoneEnabled.


2024-11-04 Version: 1.2.3
- Update API GetLoadBalancerAttribute: update response param.


2024-11-02 Version: 1.2.2
- Update API CreateListener: update param Certificates.
- Update API CreateLoadBalancer: update param ZoneMappings.
- Update API CreateRule: update param RuleConditions.
- Update API CreateRules: update param Rules.
- Update API EnableLoadBalancerAccessLog: update response param.
- Update API UpdateLoadBalancerAddressTypeConfig: update param ZoneMappings.
- Update API UpdateLoadBalancerZones: update param ZoneMappings.


2024-07-22 Version: 1.2.1
- Update API GetLoadBalancerAttribute: update response param.


2024-06-18 Version: 1.2.0
- Support API LoadBalancerJoinSecurityGroup.
- Support API LoadBalancerLeaveSecurityGroup.
- Update API GetLoadBalancerAttribute: update response param.


2024-06-11 Version: 1.1.8
- Update API CreateAScripts: update param AScripts.
- Update API UpdateAScripts: update param AScripts.


2024-06-05 Version: 1.1.7
- Update API CreateSecurityPolicy: update param Ciphers.
- Update API CreateServerGroup: add param ConnectionDrainConfig.
- Update API CreateServerGroup: add param SlowStartConfig.
- Update API ListListenerCertificates: add param CertificateIds.
- Update API ListRules: update param ListenerIds.
- Update API ListRules: update param LoadBalancerIds.
- Update API ListRules: update param RuleIds.
- Update API ListRules: update param Tag.
- Update API ListServerGroupServers: update param MaxResults.
- Update API ListServerGroups: update response param.
- Update API ListTagKeys: update response param.
- Update API ReplaceServersInServerGroup: update response param.
- Update API UpdateSecurityPolicyAttribute: update param Ciphers.
- Update API UpdateServerGroupAttribute: add param ConnectionDrainConfig.
- Update API UpdateServerGroupAttribute: add param SlowStartConfig.


2024-02-23 Version: 1.1.6
- Update API CreateSecurityPolicy: update param Ciphers.
- Update API CreateServerGroup: add param ConnectionDrainConfig.
- Update API CreateServerGroup: add param SlowStartConfig.
- Update API ListRules: update param ListenerIds.
- Update API ListRules: update param LoadBalancerIds.
- Update API ListRules: update param RuleIds.
- Update API ListRules: update param Tag.
- Update API ListServerGroups: update response param.
- Update API ListTagKeys: update response param.
- Update API UpdateSecurityPolicyAttribute: update param Ciphers.
- Update API UpdateServerGroupAttribute: add param ConnectionDrainConfig.
- Update API UpdateServerGroupAttribute: add param SlowStartConfig.


2023-12-28 Version: 1.1.5
- Generated python 2020-06-16 for Alb.

2023-12-05 Version: 1.1.4
- Generated python 2020-06-16 for Alb.

2023-11-09 Version: 1.1.3
- Generated python 2020-06-16 for Alb.

2023-11-06 Version: 1.1.2
- Generated python 2020-06-16 for Alb.

2023-11-03 Version: 1.1.1
- Generated python 2020-06-16 for Alb.

2023-10-30 Version: 1.1.0
- Generated python 2020-06-16 for Alb.

2023-09-14 Version: 1.0.19
- Generated python 2020-06-16 for Alb.

2023-07-25 Version: 1.0.18
- Support Latest APIs.

2023-04-11 Version: 1.0.17
- Support Latest APIs.

2022-11-17 Version: 1.0.16
- Support Latest APIs.

2022-10-28 Version: 1.0.15
- Support Latest APIs.

2022-09-19 Version: 1.0.14
- Support Latest APIs.

2022-08-19 Version: 1.0.13
- Support Latest APIs.

2022-05-24 Version: 1.0.12
- Support Latest APIs.

2022-05-05 Version: 1.0.11
- Support Latest APIs.

2022-03-17 Version: 1.0.10
- Support Latest APIs.

2022-03-16 Version: 1.0.9
- Support Latest APIs.

2022-01-25 Version: 1.0.8
- Support Latest APIs.

2021-12-23 Version: 1.0.7
- Support latest feature.

2021-11-30 Version: 1.0.6
- Support health check paging.

2021-11-12 Version: 1.0.5
- Support lastest API.

2021-09-26 Version: 1.0.4
- Support lastest openApis.

2021-07-29 Version: 1.0.3
- Support Alb Open API.

2021-07-15 Version: 1.0.2
- Support Alb Open API.

2021-06-09 Version: 1.0.1
- Support Alb Open API.

2021-04-30 Version: 1.0.0
- ALB OpenAPI.

