2026-12-29 Version: 2.12.3
- Update API CreateAgentSpace: add request parameters body.resourceGroupId.
- Update API GetAgentSpace: add response parameters Body.resourceGroupId.
- Update API ListAgentSpaces: add request parameters resourceGroupId.
- Update API ListAgentSpaces: add response parameters Body.agentSpaces.$.resourceGroupId.


2026-12-25 Version: 2.12.2
- Update API CreateExperimentPlan: add request parameters body.datasetVersion.
- Update API GetExperimentPlan: add response parameters Body.datasetVersion.
- Update API UpdateExperimentPlan: add request parameters body.datasetVersion.


2026-12-23 Version: 2.12.1
- Update API GetDataset: add response parameters Body.attribution.


2026-12-23 Version: 2.12.0
- Support API CreateChat.
- Support API CreateLoopieAgent.
- Support API CreateLoopieArtifactUploadToken.
- Support API CreateLoopieThread.
- Support API GetLoopieAgent.
- Support API GetLoopieArtifactDownloadUrl.
- Support API GetLoopieThread.
- Support API GetLoopieThreadData.
- Support API ListLoopieArtifacts.
- Support API ListLoopieThreads.
- Update API GetPipelineRun: add response parameters Body.backfill.
- Update API GetPipelineRun: add response parameters Body.backfillStats.
- Update API RunPipeline: add request parameters body.backfill.
- Update API RunPipeline: add response parameters Body.triggerType.


2026-12-17 Version: 2.11.0
- Support API CreateOptimizationProject.
- Support API DeleteOptimizationProject.
- Support API GetOptimizationProject.
- Support API ListOptimizationProjects.
- Support API UpdateOptimizationProject.
- Update API ListOptimizeRuns: add request parameters filters.
- Update API ListOptimizeRuns: add response parameters Body.extra.
- Update API ListOptimizeTasks: add request parameters hasActiveRun.
- Update API ListOptimizeTasks: add request parameters namePrefix.
- Update API UpdateOptimizeTask: add request parameters body.expectedUpdateTime.
- Update API UpdateOptimizeTask: add response parameters Body.extra.


2026-12-11 Version: 2.10.0
- Support API DeletePipelineDraft.
- Support API GetPipelineDraft.
- Support API ListPipelineDrafts.
- Support API PutPipelineDraft.


2026-12-09 Version: 2.9.0
- Support API CreateGym.
- Support API DeleteGym.
- Support API GetGym.
- Support API InvokeGymAction.
- Support API ListGyms.
- Support API UpdateGym.


2026-12-07 Version: 2.8.4
- Update API CreateExperimentPlan: add request parameters body.config.
- Update API CreatePipeline: add request parameters body.executePolicy.scheduled.dataWindow.
- Update API GetExperimentPlan: add response parameters Body.config.
- Update API GetPipeline: add response parameters Body.executePolicy.scheduled.dataWindow.
- Update API ListPipelines: add response parameters Body.pipelines.$.executePolicy.scheduled.dataWindow.
- Update API UpdateExperimentPlan: add request parameters body.config.
- Update API UpdatePipeline: add request parameters body.executePolicy.scheduled.dataWindow.


2026-12-04 Version: 2.8.3
- Update API CreateDataset: add request parameters body.ttlDays.
- Update API GetDataset: add response parameters Body.ttlDays.
- Update API ListDatasets: add response parameters Body.datasets.$.ttlDays.
- Update API UpdateDataset: add request parameters body.ttlDays.


2026-12-03 Version: 2.8.2
- Generated python 2026-05-20 for AgentLoop.

2026-11-29 Version: 2.8.1
- Update API CreatePipeline: add request parameters body.source.oss.
- Update API GetPipeline: add response parameters Body.source.oss.
- Update API ListPipelines: add response parameters Body.pipelines.$.source.oss.
- Update API PreviewPipeline: add request parameters body.source.oss.
- Update API PreviewPipeline: add response parameters Body.meta.failedRows.
- Update API PreviewPipeline: add response parameters Body.meta.skippedRows.
- Update API UpdatePipeline: add request parameters body.source.oss.


2026-11-23 Version: 2.6.1
- Generated python 2026-05-20 for AgentLoop.

2026-11-18 Version: 2.5.3
- Generated python 2026-05-20 for AgentLoop.

2026-11-17 Version: 2.5.2
- Generated python 2026-05-20 for AgentLoop.

2026-11-12 Version: 2.5.1
- Generated python 2026-05-20 for AgentLoop.

2026-11-12 Version: 2.5.0
- Support API CreateDatasetVersion.
- Support API DeleteDatasetVersion.
- Support API ListDatasetVersions.
- Update API GetAgentSpace: add response parameters Body.tags.
- Update API ListAgentSpaces: add request parameters tag.
- Update API ListAgentSpaces: add response parameters Body.agentSpaces.$.tags.


2026-11-11 Version: 2.4.6
- Generated python 2026-05-20 for AgentLoop.

2026-11-06 Version: 2.4.5
- Generated python 2026-05-20 for AgentLoop.

2026-11-04 Version: 2.4.4
- Generated python 2026-05-20 for AgentLoop.

2026-10-28 Version: 2.4.3
- Generated python 2026-05-20 for AgentLoop.

2026-10-20 Version: 2.4.1
- Update API CreateContextStore: add request parameters body.config.source.binding.
- Update API CreateContextStore: add request parameters body.config.source.datasetName.
- Update API CreateContextStore: add request parameters body.config.source.format.
- Update API CreateContextStore: add request parameters body.config.source.maxRecords.
- Update API CreateContextStore: add request parameters body.config.source.versionPolicy.
- Update API GetContextStore: add response parameters Body.config.miningTaskName.
- Update API GetContextStore: add response parameters Body.config.source.binding.
- Update API GetContextStore: add response parameters Body.config.source.datasetName.
- Update API GetContextStore: add response parameters Body.config.source.format.
- Update API GetContextStore: add response parameters Body.config.source.maxRecords.
- Update API GetContextStore: add response parameters Body.config.source.versionPolicy.
- Update API GetContextStore: add response parameters Body.config.sourceStatus.currentWindow.
- Update API GetContextStore: add response parameters Body.config.sourceStatus.lastRunId.


2026-10-14 Version: 2.4.0
- Support API CreateOptimizeRun.
- Support API CreateOptimizeTask.
- Support API DeleteOptimizeTask.
- Support API GetOptimizeRun.
- Support API GetOptimizeTask.
- Support API ListOptimizeRuns.
- Support API ListOptimizeTasks.
- Support API UpdateOptimizeRun.
- Support API UpdateOptimizeTask.


2026-10-10 Version: 2.3.9
- Update API CreateContextStore: add request parameters body.config.audit.
- Update API CreateContextStore: add request parameters body.config.extractionPolicy.
- Update API CreateContextStore: add request parameters body.config.scopePolicy.
- Update API CreateContextStore: add request parameters body.config.storagePolicy.
- Update API CreateContextStore: add request parameters body.config.source.dataset.
- Update API CreateContextStore: add request parameters body.config.source.trajectory.
- Update API CreateContextStore: add request parameters body.config.source.type.
- Update API CreateContextStore: add response parameters Body.strategyVersion.
- Update API DeleteContextStore: add request parameters deleteOutputDataset.
- Update API GetContextStore: add response parameters Body.config.audit.
- Update API GetContextStore: add response parameters Body.config.extractionPolicy.
- Update API GetContextStore: add response parameters Body.config.innerSource.
- Update API GetContextStore: add response parameters Body.config.observability.
- Update API GetContextStore: add response parameters Body.config.outputDataset.
- Update API GetContextStore: add response parameters Body.config.scopePolicy.
- Update API GetContextStore: add response parameters Body.config.sourceStatus.
- Update API GetContextStore: add response parameters Body.config.storagePolicy.
- Update API GetContextStore: add response parameters Body.config.strategyVersion.
- Update API GetContextStore: add response parameters Body.config.source.dataset.
- Update API GetContextStore: add response parameters Body.config.source.trajectory.
- Update API GetContextStore: add response parameters Body.config.source.type.
- Update API ListContextStores: add request parameters sourceType.
- Update API ListContextStores: add response parameters Body.results.$.sourceType.
- Update API ListContextStores: add response parameters Body.results.$.storageMode.
- Update API SearchContext: add request parameters body.includeInactive.
- Update API SearchContext: add request parameters body.scope.
- Update API SearchContext: add response parameters Body.auditStatus.
- Update API SearchContext: add response parameters Body.recallEventId.
- Update API UpdateContextStore: add request parameters body.changeNote.
- Update API UpdateContextStore: add request parameters body.config.audit.
- Update API UpdateContextStore: add request parameters body.config.extractionPolicy.
- Update API UpdateContextStore: add request parameters body.config.scopePolicy.
- Update API UpdateContextStore: add request parameters body.config.storagePolicy.
- Update API UpdateContextStore: add request parameters body.config.source.dataset.
- Update API UpdateContextStore: add request parameters body.config.source.trajectory.
- Update API UpdateContextStore: add response parameters Body.strategyVersion.


2026-10-09 Version: 2.3.8
- Update API CreatePipeline: add request parameters body.executePolicy.continuous.
- Update API CreatePipeline: add request parameters body.source.trajectory.
- Update API GetPipeline: add response parameters Body.scheduleType.
- Update API GetPipeline: add response parameters Body.executePolicy.continuous.
- Update API GetPipeline: add response parameters Body.source.trajectory.
- Update API ListPipelines: add response parameters Body.pipelines.$.executePolicy.continuous.
- Update API ListPipelines: add response parameters Body.pipelines.$.source.inputFields.
- Update API ListPipelines: add response parameters Body.pipelines.$.source.trajectory.
- Update API PreviewPipeline: add request parameters body.source.trajectory.
- Update API PreviewPipeline: add response parameters Body.meta.schema.
- Update API UpdatePipeline: add request parameters body.executePolicy.continuous.
- Update API UpdatePipeline: add request parameters body.source.trajectory.


2026-09-21 Version: 2.3.7
- Update API UpdateDataset: add request parameters body.renames.


2026-09-14 Version: 2.3.5
- Update API ListPipelines: add request parameters sinkName.
- Update API ListPipelines: add response parameters Body.pipelines.$.sink.
- Update API ListPipelines: add response parameters Body.pipelines.$.source.


2026-08-31 Version: 2.3.3
- Update API CreatePipeline: add request parameters body.sink.condition.
- Update API CreatePipeline: add request parameters body.source.dataset.
- Update API CreatePipeline: add request parameters body.source.inputFields.
- Update API GetPipeline: add response parameters Body.sink.condition.
- Update API GetPipeline: add response parameters Body.source.dataset.
- Update API GetPipeline: add response parameters Body.source.inputFields.
- Update API PreviewPipeline: add request parameters body.source.dataset.
- Update API PreviewPipeline: add request parameters body.source.inputFields.
- Update API UpdatePipeline: add request parameters body.sink.condition.
- Update API UpdatePipeline: add request parameters body.source.dataset.
- Update API UpdatePipeline: add request parameters body.source.inputFields.
- Update API UpdatePipeline: add request parameters body.source.logstore.project.


2026-07-30 Version: 2.3.1
- Update API CreateExperimentPlan: add request parameters body.pipelineName.
- Update API GetDataset: add response parameters Body.labels.
- Update API GetExperimentPlan: add response parameters Body.pipelineName.
- Update API ListDatasets: add request parameters labels.
- Update API ListDatasets: add response parameters Body.datasets.$.labels.
- Update API UpdateExperimentPlan: add request parameters body.pipelineName.


2026-07-23 Version: 2.3.0
- Support API CreateExperimentPlan.
- Support API CreateExperimentRun.
- Support API DeleteExperimentPlan.
- Support API DeleteExperimentRun.
- Support API GetExperimentPlan.
- Support API GetExperimentRun.
- Support API ListExperimentPlans.
- Support API ListExperimentRuns.
- Support API UpdateExperimentPlan.
- Support API UpdateExperimentRun.


2026-07-21 Version: 2.2.1
- Update API GetDataset: add response parameters Body.isFavorite.
- Update API ListDatasets: add response parameters Body.datasets.$.isFavorite.
- Update API UpdateContextStore: add request parameters body.status.


2026-07-14 Version: 2.2.0
- Support API CreatePipeline.
- Support API PreviewPipeline.
- Update API ExecuteQuery: add request parameters body.version.


2026-07-09 Version: 2.1.0
- Support API CancelPipelineRun.
- Support API CreateEvaluationTask.
- Support API CreateEvaluator.
- Support API CreateEvaluatorSkill.
- Support API DeleteEvaluationRun.
- Support API DeleteEvaluationTask.
- Support API DeleteEvaluator.
- Support API DeleteEvaluatorSkill.
- Support API GetEvaluationRun.
- Support API GetEvaluationTask.
- Support API GetEvaluator.
- Support API GetEvaluatorSkill.
- Support API GetPipelineRun.
- Support API GetPipelineStats.
- Support API ListEvaluationRuns.
- Support API ListEvaluationTasks.
- Support API ListEvaluatorSkills.
- Support API ListEvaluators.
- Support API ListPipelineRuns.
- Support API PausePipeline.
- Support API ResumePipeline.
- Support API RunPipeline.
- Support API TerminatePipeline.
- Support API UpdateEvaluationRun.
- Support API UpdateEvaluationTask.
- Support API UpdateEvaluator.
- Support API UpdateEvaluatorSkill.
- Update API CreateAgentSpace: add request parameters RegionId.
- Update API CreateAgentSpace: add request parameters body.trajectoryStoreEnabled.
- Update API ExecuteQuery: add request parameters body.from.
- Update API ExecuteQuery: add request parameters body.length.
- Update API ExecuteQuery: add request parameters body.maxOutputLength.
- Update API ExecuteQuery: add request parameters body.offset.
- Update API ExecuteQuery: add request parameters body.to.
- Update API ExecuteQuery: add response parameters Body.meta.truncation.
- Update API GetPipeline: add response parameters Body.committedWatermark.
- Update API GetPipeline: add response parameters Body.nextTriggerTime.
- Update API GetPipeline: add response parameters Body.scheduleStatus.
- Update API ListAgentSpaces: add request parameters regionId.
- Update API ListPipelines: add request parameters scheduleStatus.
- Update API ListPipelines: add request parameters scheduleType.
- Update API ListPipelines: add response parameters Body.totalCount.
- Update API ListPipelines: add response parameters Body.pipelines.$.executePolicy.
- Update API ListPipelines: add response parameters Body.pipelines.$.scheduleStatus.
- Update API ListPipelines: add response parameters Body.pipelines.$.scheduleType.


2026-06-22 Version: 2.0.0
- Support API AddDatasetData.
- Delete API AddMem0Memories.
- Delete API DeleteMem0Memories.
- Delete API DeleteMem0Memory.
- Delete API GetMem0Memories.
- Delete API GetMem0Memory.
- Delete API SearchMem0Memories.
- Delete API UpdateMem0Memory.
- Delete API ValidateMem0APIKey.


2026-06-16 Version: 1.0.0
- Generated python 2026-05-20 for AgentLoop.

