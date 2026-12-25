2026-12-25 Version: 2.12.1
- Update API ListResponseRuleFields: add request parameters ResponseTriggerType.


2026-12-23 Version: 2.12.0
- Support API GetGlobalConfig.
- Support API GetRemoteConfig.
- Support API ListIncidentInvestigations.
- Support API UpdateGlobalConfig.
- Support API UpdateTags.


2026-12-22 Version: 2.11.0
- Support API ListResponseRuleExecutionLogs.
- Support API ValidateResponseRule.


2026-12-21 Version: 2.10.1
- Update API CreateResponseRule: add request parameters ResponseExecutionMode.
- Update API ListResponseRules: add request parameters ReadOnly.
- Update API ListResponseRules: add request parameters ResponseExecutionMode.
- Update API ListResponseRules: add request parameters ResponseRuleId.
- Update API ListResponseRules: add response parameters Body.ResponseRules.$.ContentHash.
- Update API ListResponseRules: add response parameters Body.ResponseRules.$.ResponseExecutionMode.
- Update API UpdateResponseRule: add request parameters ResponseExecutionMode.


2026-12-15 Version: 2.10.0
- Support API CreateDataConnector.
- Support API DeleteDataConnector.
- Support API GetDataConnector.
- Support API GetDataIngestion.
- Update API ListDataIngestions: add response parameters Body.DataIngestions.$.ProductId.


2026-12-10 Version: 2.9.0
- Support API CreateDataSetRecord.
- Update API CreateDataSet: add request parameters DataSetFieldNames.
- Update API ListDataSetRecords: add request parameters DataSetRecordId.


2026-12-09 Version: 2.8.5
- Update API ListIncidents: add request parameters Flow.
- Update API ListIncidents: add request parameters SnapshotId.


2026-12-04 Version: 2.8.4
- Update API GetDetectionStatistic: add response parameters Body.DetectionStatistic.EntityAggregationRuleCount.
- Update API GetDetectionStatistic: add response parameters Body.DetectionStatistic.ScheduleRuleCount.


2026-12-04 Version: 2.8.3
- Generated python 2024-12-12 for cloud-siem.

2026-11-25 Version: 2.8.2
- Generated python 2024-12-12 for cloud-siem.

2026-11-06 Version: 2.8.1
- Update API ListDetectionRules: add request parameters LogSchemaIds.


2026-10-21 Version: 2.8.0
- Support API GetIncidentInvestigation.
- Update API GetDataStorage: add response parameters Body.Data.DeliverySettings.
- Update API GetDataStorage: add response parameters Body.Data.DeliverySettingsError.
- Update API GetDataStorage: add response parameters Body.Data.SasLogStores.$.AccountDeliveries.
- Update API UpdateDataStorage: add request parameters ConfigurationVersion.
- Update API UpdateDataStorage: add request parameters MultiAccountDeliveryEnabled.
- Update API UpdateDataStorage: add request parameters TargetProject.
- Update API UpdateDataStorageDelivery: add request parameters AutoIncludeNewAccounts.
- Update API UpdateDataStorageDelivery: add request parameters ConfigurationVersion.
- Update API UpdateDataStorageDelivery: add request parameters SelectedAccountIds.
- Update API UpdateDataStorageDelivery: add request parameters SubUserId.
- Update API UpdateDataStorageDelivery: add request parameters TargetProject.


2026-08-03 Version: 2.5.2
- Update API ListIncidents: add request parameters DetectionRuleIds.
- Update API ListIncidents: add response parameters Body.Incidents.$.DetectionRuleName.


2026-07-16 Version: 2.5.0
- Support API DeleteNormalizationSchema.
- Support API UpdateDataConnector.
- Update API ListIncidents: add request parameters IncidentStatusList.
- Update API ListIncidents: add response parameters Body.Incidents.$.AlertInfos.
- Update API ListIncidents: add response parameters Body.Incidents.$.AttckTactics.
- Update API ListIncidents: add response parameters Body.Incidents.$.EntityInfos.
- Update API ListIncidents: add response parameters Body.Incidents.$.IncidentDescription.


2026-07-06 Version: 2.4.0
- Support API ListDataConnectors.
- Support API UpdateAlert.


2026-07-03 Version: 2.3.0
- Support API GetAlert.
- Support API GetResponseRuleStatistic.
- Support API ListAlerts.
- Support API ListNormalizationSecurityDomains.
- Support API ListQueryViews.
- Support API ListResponseRuleFields.
- Support API ListTags.
- Update API CreateNormalizationRule: add request parameters NormalizationSecurityDomainId.
- Update API CreateNormalizationSchema: add request parameters NormalizationFieldSource.
- Update API CreateNormalizationSchema: add request parameters NormalizationSecurityDomainId.
- Update API CreateNormalizationSchema: add request parameters ProductId.
- Update API CreateNormalizationSchema: add request parameters VendorId.
- Update API ExecuteLogQuery: add request parameters LogCondition.
- Update API GetDataStorage: add response parameters Body.Data.RecordLogStores.
- Update API GetDetectionStatistic: add response parameters Body.DetectionStatistic.AiPoweredAggregationRuleCount.
- Update API GetIncident: add response parameters Body.Incident.ResponseTime.
- Update API GetNormalizationRule: add request parameters NormalizationSecurityDomainId.
- Update API GetNormalizationRule: add response parameters Body.NormalizationRule.NormalizationFieldSource.
- Update API GetNormalizationRule: add response parameters Body.NormalizationRule.NormalizationSecurityDomainId.
- Update API GetNormalizationSchema: add response parameters Body.NormalizationSchema.NormalizationFieldSource.
- Update API GetNormalizationSchema: add response parameters Body.NormalizationSchema.NormalizationSecurityDomainId.
- Update API GetNormalizationSchema: add response parameters Body.NormalizationSchema.ProductId.
- Update API GetNormalizationSchema: add response parameters Body.NormalizationSchema.RecommendEntities.
- Update API GetNormalizationSchema: add response parameters Body.NormalizationSchema.VendorId.
- Update API ListIncidents: add response parameters Body.Incidents.$.ResponseTime.
- Update API ListNormalizationFields: add request parameters NormalizationFieldSource.
- Update API ListNormalizationFields: add request parameters NormalizationSchemaType.
- Update API ListNormalizationFields: add response parameters Body.NormalizationFields.$.NormalizationSecurityDomainId.
- Update API ListNormalizationRules: add request parameters NormalizationSecurityDomainId.
- Update API ListNormalizationRules: add response parameters Body.NormalizationRules.$.NormalizationFieldSource.
- Update API ListNormalizationRules: add response parameters Body.NormalizationRules.$.NormalizationSecurityDomainId.
- Update API ListNormalizationSchemas: add request parameters NormalizationFieldSource.
- Update API ListNormalizationSchemas: add request parameters NormalizationSecurityDomainId.
- Update API ListNormalizationSchemas: add response parameters Body.NormalizationSchemas.$.NormalizationFieldSource.
- Update API ListNormalizationSchemas: add response parameters Body.NormalizationSchemas.$.NormalizationSchemaType.
- Update API ListNormalizationSchemas: add response parameters Body.NormalizationSchemas.$.NormalizationSecurityDomainId.
- Update API ListNormalizationSchemas: add response parameters Body.NormalizationSchemas.$.ProductId.
- Update API ListNormalizationSchemas: add response parameters Body.NormalizationSchemas.$.RecommendEntities.
- Update API ListNormalizationSchemas: add response parameters Body.NormalizationSchemas.$.VendorId.
- Update API SetDefaultNormalizationRuleVersion: add response parameters Body.NormalizationRuleVersion.NormalizationSecurityDomainId.
- Update API UpdateNormalizationRule: add request parameters NormalizationSecurityDomainId.


2026-07-03 Version: 2.3.0
- Support API GetAlert.
- Support API GetResponseRuleStatistic.
- Support API ListAlerts.
- Support API ListNormalizationSecurityDomains.
- Support API ListQueryViews.
- Support API ListResponseRuleFields.
- Support API ListTags.
- Update API CreateNormalizationRule: add request parameters NormalizationSecurityDomainId.
- Update API CreateNormalizationSchema: add request parameters NormalizationFieldSource.
- Update API CreateNormalizationSchema: add request parameters NormalizationSecurityDomainId.
- Update API CreateNormalizationSchema: add request parameters ProductId.
- Update API CreateNormalizationSchema: add request parameters VendorId.
- Update API ExecuteLogQuery: add request parameters LogCondition.
- Update API GetDataStorage: add response parameters Body.Data.RecordLogStores.
- Update API GetDetectionStatistic: add response parameters Body.DetectionStatistic.AiPoweredAggregationRuleCount.
- Update API GetIncident: add response parameters Body.Incident.ResponseTime.
- Update API GetNormalizationRule: add request parameters NormalizationSecurityDomainId.
- Update API GetNormalizationRule: add response parameters Body.NormalizationRule.NormalizationFieldSource.
- Update API GetNormalizationRule: add response parameters Body.NormalizationRule.NormalizationSecurityDomainId.
- Update API GetNormalizationSchema: add response parameters Body.NormalizationSchema.NormalizationFieldSource.
- Update API GetNormalizationSchema: add response parameters Body.NormalizationSchema.NormalizationSecurityDomainId.
- Update API GetNormalizationSchema: add response parameters Body.NormalizationSchema.ProductId.
- Update API GetNormalizationSchema: add response parameters Body.NormalizationSchema.RecommendEntities.
- Update API GetNormalizationSchema: add response parameters Body.NormalizationSchema.VendorId.
- Update API ListIncidents: add response parameters Body.Incidents.$.ResponseTime.
- Update API ListNormalizationFields: add request parameters NormalizationFieldSource.
- Update API ListNormalizationFields: add request parameters NormalizationSchemaType.
- Update API ListNormalizationFields: add response parameters Body.NormalizationFields.$.NormalizationSecurityDomainId.
- Update API ListNormalizationRules: add request parameters NormalizationSecurityDomainId.
- Update API ListNormalizationRules: add response parameters Body.NormalizationRules.$.NormalizationFieldSource.
- Update API ListNormalizationRules: add response parameters Body.NormalizationRules.$.NormalizationSecurityDomainId.
- Update API ListNormalizationSchemas: add request parameters NormalizationFieldSource.
- Update API ListNormalizationSchemas: add request parameters NormalizationSecurityDomainId.
- Update API ListNormalizationSchemas: add response parameters Body.NormalizationSchemas.$.NormalizationFieldSource.
- Update API ListNormalizationSchemas: add response parameters Body.NormalizationSchemas.$.NormalizationSchemaType.
- Update API ListNormalizationSchemas: add response parameters Body.NormalizationSchemas.$.NormalizationSecurityDomainId.
- Update API ListNormalizationSchemas: add response parameters Body.NormalizationSchemas.$.ProductId.
- Update API ListNormalizationSchemas: add response parameters Body.NormalizationSchemas.$.RecommendEntities.
- Update API ListNormalizationSchemas: add response parameters Body.NormalizationSchemas.$.VendorId.
- Update API SetDefaultNormalizationRuleVersion: add response parameters Body.NormalizationRuleVersion.NormalizationSecurityDomainId.
- Update API UpdateNormalizationRule: add request parameters NormalizationSecurityDomainId.


2026-07-03 Version: 2.3.0
- Support API GetAlert.
- Support API GetResponseRuleStatistic.
- Support API ListAlerts.
- Support API ListNormalizationSecurityDomains.
- Support API ListQueryViews.
- Support API ListResponseRuleFields.
- Support API ListTags.
- Update API CreateNormalizationRule: add request parameters NormalizationSecurityDomainId.
- Update API CreateNormalizationSchema: add request parameters NormalizationFieldSource.
- Update API CreateNormalizationSchema: add request parameters NormalizationSecurityDomainId.
- Update API CreateNormalizationSchema: add request parameters ProductId.
- Update API CreateNormalizationSchema: add request parameters VendorId.
- Update API ExecuteLogQuery: add request parameters LogCondition.
- Update API GetDataStorage: add response parameters Body.Data.RecordLogStores.
- Update API GetDetectionStatistic: add response parameters Body.DetectionStatistic.AiPoweredAggregationRuleCount.
- Update API GetIncident: add response parameters Body.Incident.ResponseTime.
- Update API GetNormalizationRule: add request parameters NormalizationSecurityDomainId.
- Update API GetNormalizationRule: add response parameters Body.NormalizationRule.NormalizationFieldSource.
- Update API GetNormalizationRule: add response parameters Body.NormalizationRule.NormalizationSecurityDomainId.
- Update API GetNormalizationSchema: add response parameters Body.NormalizationSchema.NormalizationFieldSource.
- Update API GetNormalizationSchema: add response parameters Body.NormalizationSchema.NormalizationSecurityDomainId.
- Update API GetNormalizationSchema: add response parameters Body.NormalizationSchema.ProductId.
- Update API GetNormalizationSchema: add response parameters Body.NormalizationSchema.RecommendEntities.
- Update API GetNormalizationSchema: add response parameters Body.NormalizationSchema.VendorId.
- Update API ListIncidents: add response parameters Body.Incidents.$.ResponseTime.
- Update API ListNormalizationFields: add request parameters NormalizationFieldSource.
- Update API ListNormalizationFields: add request parameters NormalizationSchemaType.
- Update API ListNormalizationFields: add response parameters Body.NormalizationFields.$.NormalizationSecurityDomainId.
- Update API ListNormalizationRules: add request parameters NormalizationSecurityDomainId.
- Update API ListNormalizationRules: add response parameters Body.NormalizationRules.$.NormalizationFieldSource.
- Update API ListNormalizationRules: add response parameters Body.NormalizationRules.$.NormalizationSecurityDomainId.
- Update API ListNormalizationSchemas: add request parameters NormalizationFieldSource.
- Update API ListNormalizationSchemas: add request parameters NormalizationSecurityDomainId.
- Update API ListNormalizationSchemas: add response parameters Body.NormalizationSchemas.$.NormalizationFieldSource.
- Update API ListNormalizationSchemas: add response parameters Body.NormalizationSchemas.$.NormalizationSchemaType.
- Update API ListNormalizationSchemas: add response parameters Body.NormalizationSchemas.$.NormalizationSecurityDomainId.
- Update API ListNormalizationSchemas: add response parameters Body.NormalizationSchemas.$.ProductId.
- Update API ListNormalizationSchemas: add response parameters Body.NormalizationSchemas.$.RecommendEntities.
- Update API ListNormalizationSchemas: add response parameters Body.NormalizationSchemas.$.VendorId.
- Update API SetDefaultNormalizationRuleVersion: add response parameters Body.NormalizationRuleVersion.NormalizationSecurityDomainId.
- Update API UpdateNormalizationRule: add request parameters NormalizationSecurityDomainId.


2026-04-28 Version: 2.2.2
- Update API GetDataStorage: add response parameters Body.Data.UnusedLogStores.
- Update API GetDataStorage: add response parameters Body.Data.NormalizationLogStores.$.UsedCapacity.
- Update API GetDataStorage: add response parameters Body.Data.SasLogStores.$.UsedCapacity.


2026-04-28 Version: 2.2.1
- Update API CreateDetectionRule: add request parameters AlertAttCkMapping.
- Update API CreateDetectionRule: add request parameters AlertLevelMapping.
- Update API CreateDetectionRule: add request parameters AlertTypeMapping.
- Update API ListDataSetRecords: add request parameters Filter.
- Update API ListDataSetRecords: add request parameters Order.
- Update API ListDataSetRecords: add request parameters OrderField.
- Update API ListDetectionRules: add response parameters Body.DetectionRules.$.AlertAttCkMapping.
- Update API ListDetectionRules: add response parameters Body.DetectionRules.$.AlertLevelMapping.
- Update API ListDetectionRules: add response parameters Body.DetectionRules.$.AlertTypeMapping.
- Update API UpdateDetectionRule: add request parameters AlertAttCkMapping.
- Update API UpdateDetectionRule: add request parameters AlertLevelMapping.
- Update API UpdateDetectionRule: add request parameters AlertTypeMapping.


2026-04-21 Version: 2.2.0
- Support API CreateAutoDisposeConfig.
- Support API ExecuteAutoDisposeRecords.
- Support API GetAutoDisposeConfig.
- Support API ListAutoDisposeEntities.
- Support API UpdateAutoDisposeConfig.
- Support API UpdateAutoDisposeRecord.


2026-04-15 Version: 2.1.0
- Support API CreateResponseRule.
- Support API DeleteResponseRule.
- Support API ListResponseRules.
- Support API UpdateResponseRule.


2026-04-15 Version: 2.1.0
- Support API CreateResponseRule.
- Support API DeleteResponseRule.
- Support API ListResponseRules.
- Support API UpdateResponseRule.


2026-03-25 Version: 2.0.2
- Update API ListDataIngestions: add request parameters NormalizationSchemaIds.


2026-02-10 Version: 2.0.1
- Update API ListTrafficStatistics: add request parameters TrafficType.


2026-02-04 Version: 2.0.0
- Support API CreateNormalizationSchema.
- Support API RefreshDataSource.
- Support API UpdateNormalizationSchema.
- Update API CreateDataSource: delete request parameters DataSourceStores.$.CreateTime.
- Update API CreateDataSource: delete request parameters DataSourceStores.$.UpdateTime.
- Update API CreateDataSource: delete request parameters UpdateTime.
- Update API CreateDetectionRule: add request parameters AlertDescription.
- Update API CreateDetectionRule: add request parameters AlertName.
- Update API CreateNormalizationRule: add request parameters ExtendFieldStoreMode.
- Update API GetIncident: add response parameters Body.Incident.Owner.
- Update API GetNormalizationRule: add response parameters Body.NormalizationRule.ExtendFieldStoreMode.
- Update API GetNormalizationSchema: add response parameters Body.NormalizationSchema.NormalizationSchemaDescription.
- Update API GetNormalizationSchema: add response parameters Body.NormalizationSchema.NormalizationSchemaFrom.
- Update API GetNormalizationSchema: add response parameters Body.NormalizationSchema.NormalizationSchemaReferences.
- Update API GetNormalizationSchema: add response parameters Body.NormalizationSchema.NormalizationFields.$.CreateTime.
- Update API GetNormalizationSchema: add response parameters Body.NormalizationSchema.NormalizationFields.$.NormalizationFieldFrom.
- Update API GetNormalizationSchema: add response parameters Body.NormalizationSchema.NormalizationFields.$.NormalizationFieldJsonIndexAll.
- Update API GetNormalizationSchema: add response parameters Body.NormalizationSchema.NormalizationFields.$.NormalizationFieldJsonKeys.
- Update API GetNormalizationSchema: add response parameters Body.NormalizationSchema.NormalizationFields.$.NormalizationFieldRequired.
- Update API GetNormalizationSchema: add response parameters Body.NormalizationSchema.NormalizationFields.$.NormalizationFieldTokenize.
- Update API GetNormalizationSchema: add response parameters Body.NormalizationSchema.NormalizationFields.$.UpdateTime.
- Update API ListDataSources: add response parameters Body.DataSources.$.DataSourceStores.$.DataSourceStoreStatusCode.
- Update API ListDetectionRules: add response parameters Body.DetectionRules.$.AlertDescription.
- Update API ListDetectionRules: add response parameters Body.DetectionRules.$.AlertName.
- Update API ListIncidents: add request parameters Owners.
- Update API ListIncidents: add response parameters Body.Incidents.$.DetectionRuleId.
- Update API ListIncidents: add response parameters Body.Incidents.$.Owner.
- Update API ListNormalizationFields: add response parameters Body.NormalizationFields.$.CreateTime.
- Update API ListNormalizationFields: add response parameters Body.NormalizationFields.$.NormalizationFieldFrom.
- Update API ListNormalizationFields: add response parameters Body.NormalizationFields.$.NormalizationFieldJsonIndexAll.
- Update API ListNormalizationFields: add response parameters Body.NormalizationFields.$.NormalizationFieldJsonKeys.
- Update API ListNormalizationFields: add response parameters Body.NormalizationFields.$.NormalizationFieldRequired.
- Update API ListNormalizationFields: add response parameters Body.NormalizationFields.$.NormalizationFieldTokenize.
- Update API ListNormalizationFields: add response parameters Body.NormalizationFields.$.UpdateTime.
- Update API ListNormalizationRules: add response parameters Body.NormalizationRules.$.ExtendFieldStoreMode.
- Update API ListNormalizationSchemas: add response parameters Body.NormalizationSchemas.$.CreateTime.
- Update API ListNormalizationSchemas: add response parameters Body.NormalizationSchemas.$.NormalizationSchemaDescription.
- Update API ListNormalizationSchemas: add response parameters Body.NormalizationSchemas.$.NormalizationSchemaFrom.
- Update API ListNormalizationSchemas: add response parameters Body.NormalizationSchemas.$.TargetLogStore.
- Update API ListNormalizationSchemas: add response parameters Body.NormalizationSchemas.$.TargetStoreView.
- Update API ListNormalizationSchemas: add response parameters Body.NormalizationSchemas.$.UpdateTime.
- Update API UpdateDetectionRule: add request parameters AlertDescription.
- Update API UpdateDetectionRule: add request parameters AlertName.
- Update API UpdateNormalizationRule: add request parameters ExtendFieldStoreMode.
- Update API UpdateNormalizationRule: add request parameters NormalizationCategoryId.
- Update API ValidateNormalizationRule: add request parameters ExtendFieldStoreMode.
- Update API ValidateNormalizationRule: add request parameters LogSample.
- Update API ValidateNormalizationRule: add request parameters NormalizationRuleExpression.
- Update API ValidateNormalizationRule: add request parameters NormalizationRuleMode.
- Update API ValidateNormalizationRule: add request parameters ProductId.
- Update API ValidateNormalizationRule: add request parameters VendorId.
- Update API ValidateNormalizationRule: add response parameters Body.ValidateResult.$.LogFieldName.
- Update API ValidateNormalizationRule: add response parameters Body.ValidateResult.$.LogFieldValue.
- Update API ValidateNormalizationRule: add response parameters Body.ValidateResult.$.NormalizationFieldFrom.
- Update API ValidateNormalizationRule: add response parameters Body.ValidateResult.$.NormalizationFieldReserved.
- Update API ValidateNormalizationRule: add response parameters Body.ValidateResult.$.NormalizationFieldType.
- Update API ValidateNormalizationRule: add response parameters Body.ValidateResult.$.NormalizationFieldValidationReason.
- Update API ValidateNormalizationRule: add response parameters Body.ValidateResult.$.NormalizationFieldValidationStatus.


2025-11-04 Version: 1.0.1
- Update API CreateDetectionRule: add request parameters DetectionRuleTemplateId.
- Update API CreateDetectionRule: add request parameters DetectionRuleTemplateVersion.
- Update API ListIncidents: add response parameters Body.Incidents.$.IncidentTags.


2025-10-14 Version: 1.0.0
- Generated python 2024-12-12 for cloud-siem.

