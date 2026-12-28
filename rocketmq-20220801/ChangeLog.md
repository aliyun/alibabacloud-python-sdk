2026-12-28 Version: 6.0.1
- Update API ExecuteMigrationOperation: add response parameters Body.data.createTimestamp.
- Update API ExecuteMigrationOperation: add response parameters Body.data.updateTimestamp.
- Update API GetConsumerGroup: add response parameters Body.data.createTimestamp.
- Update API GetConsumerGroup: add response parameters Body.data.updateTimestamp.
- Update API GetDisasterRecoveryItem: add response parameters Body.data.createTimestamp.
- Update API GetDisasterRecoveryItem: add response parameters Body.data.updateTimestamp.
- Update API GetDisasterRecoveryPlan: add response parameters Body.data.createTimestamp.
- Update API GetDisasterRecoveryPlan: add response parameters Body.data.updateTimestamp.
- Update API GetInstance: add response parameters Body.data.createTimestamp.
- Update API GetInstance: add response parameters Body.data.expireTimestamp.
- Update API GetInstance: add response parameters Body.data.gmtEndTimestamp.
- Update API GetInstance: add response parameters Body.data.gmtStartTimestamp.
- Update API GetInstance: add response parameters Body.data.releaseTimestamp.
- Update API GetInstance: add response parameters Body.data.startTimestamp.
- Update API GetInstance: add response parameters Body.data.updateTimestamp.
- Update API GetMessageDetail: add response parameters Body.data.bornTimestamp.
- Update API GetMessageDetail: add response parameters Body.data.storeTimestamp.
- Update API GetTopic: add response parameters Body.data.createTimestamp.
- Update API GetTopic: add response parameters Body.data.updateTimestamp.
- Update API GetTrace: add response parameters Body.data.brokerInfo.presetDelayTimestamp.
- Update API GetTrace: add response parameters Body.data.brokerInfo.operations.$.operateTimestamp.
- Update API GetTrace: add response parameters Body.data.consumerInfos.$.deadLetterInfo.toDlqTimestamp.
- Update API GetTrace: add response parameters Body.data.consumerInfos.$.records.$.operations.$.operateTimestamp.
- Update API GetTrace: add response parameters Body.data.messageInfo.bornTimestamp.
- Update API GetTrace: add response parameters Body.data.messageInfo.storeTimestamp.
- Update API GetTrace: add response parameters Body.data.producerInfo.records.$.arriveTimestamp.
- Update API GetTrace: add response parameters Body.data.producerInfo.records.$.produceTimestamp.
- Update API GetTrace: add response parameters Body.data.producerInfo.records.$.recallTimestamp.
- Update API ListAvailableZones: add response parameters Body.data.$.createTimestamp.
- Update API ListAvailableZones: add response parameters Body.data.$.updateTimestamp.
- Update API ListConsumerGroups: add response parameters Body.data.list.$.createTimestamp.
- Update API ListConsumerGroups: add response parameters Body.data.list.$.updateTimestamp.
- Update API ListDisasterRecoveryCheckpoints: add response parameters Body.data.list.$.createTimestamp.
- Update API ListDisasterRecoveryCheckpoints: add response parameters Body.data.list.$.updateTimestamp.
- Update API ListDisasterRecoveryItems: add response parameters Body.data.list.$.createTimestamp.
- Update API ListDisasterRecoveryItems: add response parameters Body.data.list.$.updateTimestamp.
- Update API ListDisasterRecoveryPlans: add response parameters Body.data.list.$.createTimestamp.
- Update API ListDisasterRecoveryPlans: add response parameters Body.data.list.$.updateTimestamp.
- Update API ListInstances: add response parameters Body.data.list.$.createTimestamp.
- Update API ListInstances: add response parameters Body.data.list.$.expireTimestamp.
- Update API ListInstances: add response parameters Body.data.list.$.gmtEndTimestamp.
- Update API ListInstances: add response parameters Body.data.list.$.gmtStartTimestamp.
- Update API ListInstances: add response parameters Body.data.list.$.releaseTimestamp.
- Update API ListInstances: add response parameters Body.data.list.$.startTimestamp.
- Update API ListInstances: add response parameters Body.data.list.$.updateTimestamp.
- Update API ListMessages: add response parameters Body.data.list.$.bornTimestamp.
- Update API ListMessages: add response parameters Body.data.list.$.storeTimestamp.
- Update API ListMigrationOperations: add response parameters Body.data.list.$.createTimestamp.
- Update API ListMigrationOperations: add response parameters Body.data.list.$.updateTimestamp.
- Update API ListMigrations: add response parameters Body.data.list.$.createTimestamp.
- Update API ListMigrations: add response parameters Body.data.list.$.updateTimestamp.
- Update API ListRegions: add response parameters Body.data.$.createTimestamp.
- Update API ListRegions: add response parameters Body.data.$.updateTimestamp.
- Update API ListTopics: add response parameters Body.data.list.$.createTimestamp.
- Update API ListTopics: add response parameters Body.data.list.$.updateTimestamp.
- Update API ListTraces: add response parameters Body.data.list.$.bornTimestamp.


2026-12-09 Version: 6.0.0
- Delete API CreateAgentConversation.
- Delete API CreateInstanceInspection.
- Delete API DeleteAgentConversation.
- Delete API DeleteInstanceInspection.
- Delete API GetAgentConversation.
- Delete API GetAgentConversationEvents.
- Delete API GetAgentConversationTimeline.
- Delete API GetInstanceInspection.
- Delete API GetInstanceInspectionReport.
- Delete API GetInstanceInspectionRun.
- Delete API ListAgentConversations.
- Delete API ListInspectionTemplates.
- Delete API ListInstanceInspectionResources.
- Delete API ListInstanceInspectionRuns.
- Delete API ListInstanceInspections.
- Delete API RespondAgentConversationAction.
- Delete API RunInstanceInspection.
- Delete API SendAgentConversationMessage.
- Delete API SteerAgentConversation.
- Delete API StopAgentConversation.
- Delete API UpdateAgentConversation.
- Delete API UpdateAgentConversationShareScope.
- Delete API UpdateInstanceInspection.
- Delete API UploadAgentConversationLog.
- Update API CreateInstance: add request parameters body.productInfo.chipType.
- Update API GetInstance: add response parameters Body.data.productInfo.chipType.


2026-10-26 Version: 5.1.0
- Support API CreateAgentConversation.
- Support API CreateInstanceInspection.
- Support API DeleteAgentConversation.
- Support API DeleteInstanceInspection.
- Support API GetAgentConversation.
- Support API GetAgentConversationEvents.
- Support API GetAgentConversationTimeline.
- Support API GetInstanceInspection.
- Support API GetInstanceInspectionReport.
- Support API GetInstanceInspectionRun.
- Support API ListAgentConversations.
- Support API ListInspectionTemplates.
- Support API ListInstanceInspectionResources.
- Support API ListInstanceInspectionRuns.
- Support API ListInstanceInspections.
- Support API RespondAgentConversationAction.
- Support API RunInstanceInspection.
- Support API SendAgentConversationMessage.
- Support API SteerAgentConversation.
- Support API StopAgentConversation.
- Support API UpdateAgentConversation.
- Support API UpdateAgentConversationShareScope.
- Support API UpdateInstanceInspection.
- Support API UploadAgentConversationLog.
- Update API CreateInstance: add request parameters body.productInfo.adaptiveElasticity.
- Update API GetInstance: add response parameters Body.data.productInfo.adaptiveElasticity.
- Update API GetInstance: add response parameters Body.data.productInfo.maxDelayTime.
- Update API GetMessageDetail: add response parameters Body.data.priority.
- Update API GetTopic: add response parameters Body.data.priority.
- Update API UpdateInstance: add request parameters body.productInfo.adaptiveElasticity.


2026-05-20 Version: 5.0.8
- Update API GetInstance: add response parameters Body.data.autoRenew.
- Update API GetInstance: add response parameters Body.data.autoRenewPeriod.


2026-05-15 Version: 5.0.7
- Update API CreateConsumerGroup: add request parameters body.exclusive.
- Update API GetConsumerGroup: add response parameters Body.data.exclusive.


2026-04-22 Version: 5.0.6
- Update API CreateInstanceAccount: add request parameters body.remark.
- Update API GetInstanceAccount: add response parameters Body.data.remark.
- Update API ListInstanceAccount: add response parameters Body.data.list.$.remark.
- Update API UpdateInstanceAccount: add request parameters remark.


2026-04-01 Version: 5.0.4
- Update API CreateInstance: add request parameters body.productInfo.drReplicationMode.
- Update API GetInstance: add response parameters Body.data.productInfo.drReplicationMode.
- Update API VerifySendMessage: add request parameters body.deliveryTimeStamp.
- Update API VerifySendMessage: add request parameters body.messageGroup.
- Update API VerifySendMessage: add request parameters body.userProperties.


2026-02-04 Version: 5.0.3
- Update API CreateInstance: add request parameters body.aclInfo.


2026-01-14 Version: 5.0.2
- Update API CreateInstance: add request parameters body.productInfo.traceOn.


2025-12-11 Version: 5.0.1
- Update API GetInstance: add response parameters Body.data.networkInfo.endpoints.$.endpointId.


2025-11-10 Version: 5.0.0
- Support API GetConsumeTimespan.
- Support API ListMigrations.
- Update API CreateConsumerGroup: add request parameters body.messageModel.
- Update API CreateConsumerGroup: add request parameters body.topicName.
- Update API CreateTopic: add request parameters body.liteTopicExpiration.
- Update API GetConsumerGroup: add response parameters Body.data.messageModel.
- Update API GetConsumerGroup: add response parameters Body.data.topicName.
- Update API GetConsumerGroupLag: add request parameters liteTopicName.
- Update API GetConsumerGroupLag: add response parameters Body.data.liteTopicLagMap.
- Update API GetConsumerGroupLag: add response parameters Body.data.topicName.
- Update API GetMessageDetail: add response parameters Body.data.liteTopicName.
- Update API GetTopic: add response parameters Body.data.liteTopicExpiration.
- Update API GetTrace: add response parameters Body.data.messageInfo.liteTopicName.
- Update API ListConsumerConnections: add request parameters liteTopicName.
- Update API ListConsumerConnections: add request parameters topicName.
- Update API ListConsumerConnections: add request The number of query or body parameters has changed from zero to many.
- Update API ListConsumerGroups: add response parameters Body.data.list.$.messageModel.
- Update API ListConsumerGroups: add response parameters Body.data.list.$.topicName.
- Update API ListMessages: add request parameters liteTopicName.
- Update API ListMessages: add response parameters Body.data.list.$.liteTopicName.
- Update API ListTopics: add response parameters Body.data.list.$.liteTopicExpiration.
- Update API ListTraces: add request parameters liteTopicName.
- Update API UpdateTopic: add request parameters body.liteTopicExpiration.
- Update API VerifySendMessage: add request parameters body.liteTopicName.


2025-10-10 Version: 4.1.2
- Update API CreateInstance: add request parameters body.productInfo.capacityType.
- Update API CreateInstance: add request parameters body.productInfo.provisionedCapacity.
- Update API GetInstance: add response parameters Body.data.productInfo.capacityType.
- Update API GetInstance: add response parameters Body.data.productInfo.provisionedCapacity.
- Update API ListInstances: add response parameters Body.data.list.$.productInfo.capacityType.


2025-09-23 Version: 4.1.1
- Generated python 2022-08-01 for RocketMQ.

2025-09-23 Version: 4.1.0
- Support API ExecuteMigrationOperation.
- Support API FinishMigrationStage.
- Support API ListMigrationOperations.


2025-08-15 Version: 4.0.0
- Update API GetTrace: add request parameters endTime.
- Update API GetTrace: add request parameters startTime.
- Update API GetTrace: add request The number of query or body parameters has changed from zero to many.


2025-07-09 Version: 3.1.3
- Generated python 2022-08-01 for RocketMQ.

2025-06-26 Version: 3.1.2
- Update API CreateDisasterRecoveryPlan: add request parameters body.instances.$.consumerGroupId.
- Update API GetDisasterRecoveryPlan: add response parameters Body.data.instances.$.consumerGroupId.
- Update API ListDisasterRecoveryPlans: add response parameters Body.data.list.$.instances.$.consumerGroupId.
- Update API UpdateDisasterRecoveryPlan: add request parameters body.instances.$.consumerGroupId.


2025-06-26 Version: 3.1.2
- Update API CreateDisasterRecoveryPlan: add request parameters body.instances.$.consumerGroupId.
- Update API GetDisasterRecoveryPlan: add response parameters Body.data.instances.$.consumerGroupId.
- Update API ListDisasterRecoveryPlans: add response parameters Body.data.list.$.instances.$.consumerGroupId.
- Update API UpdateDisasterRecoveryPlan: add request parameters body.instances.$.consumerGroupId.


2025-05-28 Version: 3.1.1
- Update API CreateConsumerGroup: add request parameters body.consumeRetryPolicy.fixedIntervalRetryTime.
- Update API GetConsumerGroup: add response parameters Body.data.consumeRetryPolicy.fixedIntervalRetryTime.
- Update API UpdateConsumerGroup: add request parameters body.consumeRetryPolicy.fixedIntervalRetryTime.


2025-04-15 Version: 3.1.0
- Support API CreateDisasterRecoveryPlan.
- Support API DeleteDisasterRecoveryItem.
- Support API GetDisasterRecoveryItem.
- Support API GetDisasterRecoveryPlan.
- Support API ListDisasterRecoveryCheckpoints.
- Support API ListDisasterRecoveryItems.
- Support API ListDisasterRecoveryPlans.
- Support API SyncDisasterRecoveryCheckpoint.
- Support API UpdateDisasterRecoveryItem.
- Support API UpdateDisasterRecoveryPlan.
- Update API ListConsumerGroupSubscriptions: add request parameters topicName.
- Update API ListConsumerGroupSubscriptions: add request The number of query or body parameters has changed from zero to many.


2025-02-19 Version: 3.0.0
- Support API GetInstanceAcl.
- Support API GetInstanceIpWhitelist.
- Update API AddDisasterRecoveryItem: update param body.
- Update API CreateInstance: update param body.
- Update API CreateInstanceAcl: update param body.
- Update API DeleteInstanceIpWhitelist: add param ipWhitelists.
- Update API DeleteInstanceIpWhitelist: update param ipWhitelist.
- Update API GetConsumerGroup: update param consumerGroupId.
- Update API GetConsumerGroup: update response param.
- Update API GetConsumerGroupLag: add param topicName.
- Update API GetInstanceAccount: update response param.
- Update API GetTrace: update response param.
- Update API ListInstanceAccount: update param pageNumber.
- Update API ListInstanceAccount: update param pageSize.
- Update API ListInstanceAcl: update param pageNumber.
- Update API ListInstanceAcl: update param pageSize.
- Update API ListInstanceIpWhitelist: update param pageNumber.
- Update API ListInstanceIpWhitelist: update param pageSize.
- Update API UpdateInstanceAccount: update param username.
- Update API UpdateInstanceAcl: update param body.


2024-12-31 Version: 2.1.0
- Support API DeleteDisasterRecoveryPlan.
- Support API ListMetricMeta.
- Support API StartDisasterRecoveryItem.
- Support API StopDisasterRecoveryItem.
- Update API GetConsumerGroupLag: update response param.


2024-12-31 Version: 2.1.0
- Support API DeleteDisasterRecoveryPlan.
- Support API ListMetricMeta.
- Support API StartDisasterRecoveryItem.
- Support API StopDisasterRecoveryItem.
- Update API GetConsumerGroupLag: update response param.


2024-12-26 Version: 2.0.0
- Support API AddDisasterRecoveryItem.
- Update API CreateConsumerGroup: update param body.
- Update API CreateInstance: update param body.
- Update API CreateTopic: update param body.
- Update API GetConsumerGroupLag: update response param.
- Update API GetInstance: update response param.
- Update API GetInstanceAccount: update response param.
- Update API GetTopic: update response param.
- Update API GetTrace: update response param.
- Update API ListConsumerGroups: update param pageNumber.
- Update API ListConsumerGroups: update param pageSize.
- Update API ListConsumerGroups: update response param.
- Update API ListInstances: add param storageSecretKey.
- Update API ListTopics: update response param.
- Update API UpdateConsumerGroup: update param body.
- Update API UpdateTopic: update param body.


2024-09-25 Version: 1.5.1
- Update API GetTrace: update param instanceId.
- Update API GetTrace: update param topicName.
- Update API GetTrace: update param messageId.
- Update API ListTraces: update param instanceId.
- Update API ListTraces: update param topicName.
- Update API ListTraces: update param endTime.
- Update API ListTraces: update param pageNumber.
- Update API ListTraces: update param pageSize.
- Update API ListTraces: update param queryType.
- Update API ListTraces: update param startTime.


2024-09-09 Version: 1.5.0
- Support API CreateInstanceAccount.
- Support API CreateInstanceAcl.
- Support API CreateInstanceIpWhitelist.
- Support API DeleteConsumerGroupSubscription.
- Support API DeleteInstanceAccount.
- Support API DeleteInstanceAcl.
- Support API DeleteInstanceIpWhitelist.
- Support API GetConsumerGroupLag.
- Support API GetConsumerGroupSubscription.
- Support API GetConsumerStack.
- Support API GetInstanceAccount.
- Support API GetMessageDetail.
- Support API GetTrace.
- Support API ListInstanceAccount.
- Support API ListInstanceAcl.
- Support API ListInstanceIpWhitelist.
- Support API ListMessages.
- Support API ListTagResources.
- Support API ListTraces.
- Support API TagResources.
- Support API UntagResources.
- Support API UpdateInstanceAccount.
- Support API UpdateInstanceAcl.
- Support API VerifyConsumeMessage.
- Support API VerifySendMessage.
- Update API ListConsumerGroupSubscriptions: update param consumerGroupId.
- Update API ListTopicSubscriptions: update param topicName.


2024-07-25 Version: 1.4.5
- Update API ListInstances: add param seriesCodes.


2024-07-03 Version: 1.4.4
- Update API CreateInstance: update param body.


2024-07-03 Version: 1.4.4
- Update API CreateInstance: update param body.


2024-05-31 Version: 1.4.3
- Update API ListInstances: update param pageNumber.
- Update API ListInstances: update param pageSize.


2024-05-28 Version: 1.4.2
- Update API GetInstance: update response param.
- Update API ListConsumerGroupSubscriptions: update response param.
- Update API ListTopicSubscriptions: update response param.


2024-03-29 Version: 1.4.1
- Update API GetInstance: update response param.
- Update API UpdateInstance: update param body.


2024-03-28 Version: 1.4.0
- Support API ListAvailableZones.
- Support API ListConsumerConnections.
- Support API ListRegions.
- Support API ListTopicSubscriptions.
- Update API ListTopics: update param pageNumber.
- Update API ListTopics: update param pageSize.


2024-02-27 Version: 1.3.0
- Support API ListAvailableZones.
- Support API ListConsumerConnections.
- Support API ListRegions.
- Support API ListTopicSubscriptions.


2024-02-21 Version: 1.2.0
- Support API ListAvailableZones.
- Support API ListRegions.


2023-10-09 Version: 1.1.2
- Generated python 2022-08-01 for RocketMQ.

2023-10-09 Version: 1.1.1
- Generated python 2022-08-01 for RocketMQ.

2023-09-28 Version: 1.1.0
- Generated python 2022-08-01 for RocketMQ.

2023-05-08 Version: 1.0.5
- Optimize some APIs.

2023-02-08 Version: 1.0.4
- Support Dead Letter.
- Support ResourceGroup.

2023-01-11 Version: 1.0.3
- Delete consumerGroupId from topic and group api.
- Support for Dead Letter.

2022-12-16 Version: 1.0.2
- Add CreateInstance api.
- Optimize GetInstance and UpdateInstance params and results.

2022-09-13 Version: 1.0.1
- Remove ResourceGroupId from api.

2022-08-04 Version: 1.0.0
- Init RocketMQ v5 OpenAPI.

