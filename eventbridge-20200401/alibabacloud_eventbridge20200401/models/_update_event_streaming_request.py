# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_eventbridge20200401 import models as main_models
from darabonba.model import DaraModel

class UpdateEventStreamingRequest(DaraModel):
    def __init__(
        self,
        description: str = None,
        event_streaming_name: str = None,
        filter_pattern: str = None,
        metadata: str = None,
        run_options: main_models.UpdateEventStreamingRequestRunOptions = None,
        sink: main_models.UpdateEventStreamingRequestSink = None,
        source: main_models.UpdateEventStreamingRequestSource = None,
        transforms: List[main_models.UpdateEventStreamingRequestTransforms] = None,
    ):
        # The description of the event stream.
        self.description = description
        # The name of the event stream.
        # 
        # This parameter is required.
        self.event_streaming_name = event_streaming_name
        # The event filtering rule. If you do not specify this parameter, all events are matched. For more information, see [Event patterns](https://www.alibabacloud.com/help/en/eventbridge/user-guide/event-patterns).
        self.filter_pattern = filter_pattern
        # The common JSON Configurations for the event provider (mutually exclusive with Source).
        self.metadata = metadata
        # The runtime environment parameters.
        self.run_options = run_options
        # The event target. You must select exactly one sink type.
        self.sink = sink
        # The event provider. You must select exactly one source type and configure its parameters.
        self.source = source
        # The transform-related configurations.
        self.transforms = transforms

    def validate(self):
        if self.run_options:
            self.run_options.validate()
        if self.sink:
            self.sink.validate()
        if self.source:
            self.source.validate()
        if self.transforms:
            for v1 in self.transforms:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.event_streaming_name is not None:
            result['EventStreamingName'] = self.event_streaming_name

        if self.filter_pattern is not None:
            result['FilterPattern'] = self.filter_pattern

        if self.metadata is not None:
            result['Metadata'] = self.metadata

        if self.run_options is not None:
            result['RunOptions'] = self.run_options.to_map()

        if self.sink is not None:
            result['Sink'] = self.sink.to_map()

        if self.source is not None:
            result['Source'] = self.source.to_map()

        result['Transforms'] = []
        if self.transforms is not None:
            for k1 in self.transforms:
                result['Transforms'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('EventStreamingName') is not None:
            self.event_streaming_name = m.get('EventStreamingName')

        if m.get('FilterPattern') is not None:
            self.filter_pattern = m.get('FilterPattern')

        if m.get('Metadata') is not None:
            self.metadata = m.get('Metadata')

        if m.get('RunOptions') is not None:
            temp_model = main_models.UpdateEventStreamingRequestRunOptions()
            self.run_options = temp_model.from_map(m.get('RunOptions'))

        if m.get('Sink') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSink()
            self.sink = temp_model.from_map(m.get('Sink'))

        if m.get('Source') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSource()
            self.source = temp_model.from_map(m.get('Source'))

        self.transforms = []
        if m.get('Transforms') is not None:
            for k1 in m.get('Transforms'):
                temp_model = main_models.UpdateEventStreamingRequestTransforms()
                self.transforms.append(temp_model.from_map(k1))

        return self

class UpdateEventStreamingRequestTransforms(DaraModel):
    def __init__(
        self,
        ai_chunk_transform_parameters: main_models.AiChunkTransformParameters = None,
        ai_classify_transform_parameters: main_models.AiClassifyTransformParameters = None,
        ai_embed_transform_parameters: main_models.AiEmbedTransformParameters = None,
        ai_extract_transform_parameters: main_models.AiExtractTransformParameters = None,
        ai_filter_transform_parameters: main_models.AiFilterTransformParameters = None,
        ai_prep_search_transform_parameters: main_models.AiPrepSearchTransformParameters = None,
        ai_redact_transform_parameters: main_models.AiRedactTransformParameters = None,
        ai_sentiment_analysis_transform_parameters: main_models.AiSentimentAnalysisTransformParameters = None,
        ai_summarize_transform_parameters: main_models.AiSummarizeTransformParameters = None,
        ai_translate_transform_parameters: main_models.AiTranslateTransformParameters = None,
        arn: str = None,
        bai_lian_agent_transform_parameters: main_models.BaiLianAgentTransformParameters = None,
        dash_scope_transform_parameters: main_models.DashScopeTransformParameters = None,
    ):
        # The AI local text chunking parameters.
        self.ai_chunk_transform_parameters = ai_chunk_transform_parameters
        # The AI text classification parameters.
        self.ai_classify_transform_parameters = ai_classify_transform_parameters
        # The AI vectorization parameters.
        self.ai_embed_transform_parameters = ai_embed_transform_parameters
        # The AI information extraction parameters.
        self.ai_extract_transform_parameters = ai_extract_transform_parameters
        # The AI conditional filtering parameters.
        self.ai_filter_transform_parameters = ai_filter_transform_parameters
        # The AI semantic chunking parameters.
        self.ai_prep_search_transform_parameters = ai_prep_search_transform_parameters
        # The AI data masking parameters.
        self.ai_redact_transform_parameters = ai_redact_transform_parameters
        # The AI emotion analysis parameters.
        self.ai_sentiment_analysis_transform_parameters = ai_sentiment_analysis_transform_parameters
        # The AI summarization parameters.
        self.ai_summarize_transform_parameters = ai_summarize_transform_parameters
        # The AI translation parameters.
        self.ai_translate_transform_parameters = ai_translate_transform_parameters
        # The ARN of the cloud service, such as the ARN of a function in Function Compute.
        self.arn = arn
        # The Model Studio agent transform parameters.
        self.bai_lian_agent_transform_parameters = bai_lian_agent_transform_parameters
        # The DashScope model transform parameters.
        self.dash_scope_transform_parameters = dash_scope_transform_parameters

    def validate(self):
        if self.ai_chunk_transform_parameters:
            self.ai_chunk_transform_parameters.validate()
        if self.ai_classify_transform_parameters:
            self.ai_classify_transform_parameters.validate()
        if self.ai_embed_transform_parameters:
            self.ai_embed_transform_parameters.validate()
        if self.ai_extract_transform_parameters:
            self.ai_extract_transform_parameters.validate()
        if self.ai_filter_transform_parameters:
            self.ai_filter_transform_parameters.validate()
        if self.ai_prep_search_transform_parameters:
            self.ai_prep_search_transform_parameters.validate()
        if self.ai_redact_transform_parameters:
            self.ai_redact_transform_parameters.validate()
        if self.ai_sentiment_analysis_transform_parameters:
            self.ai_sentiment_analysis_transform_parameters.validate()
        if self.ai_summarize_transform_parameters:
            self.ai_summarize_transform_parameters.validate()
        if self.ai_translate_transform_parameters:
            self.ai_translate_transform_parameters.validate()
        if self.bai_lian_agent_transform_parameters:
            self.bai_lian_agent_transform_parameters.validate()
        if self.dash_scope_transform_parameters:
            self.dash_scope_transform_parameters.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ai_chunk_transform_parameters is not None:
            result['AiChunkTransformParameters'] = self.ai_chunk_transform_parameters.to_map()

        if self.ai_classify_transform_parameters is not None:
            result['AiClassifyTransformParameters'] = self.ai_classify_transform_parameters.to_map()

        if self.ai_embed_transform_parameters is not None:
            result['AiEmbedTransformParameters'] = self.ai_embed_transform_parameters.to_map()

        if self.ai_extract_transform_parameters is not None:
            result['AiExtractTransformParameters'] = self.ai_extract_transform_parameters.to_map()

        if self.ai_filter_transform_parameters is not None:
            result['AiFilterTransformParameters'] = self.ai_filter_transform_parameters.to_map()

        if self.ai_prep_search_transform_parameters is not None:
            result['AiPrepSearchTransformParameters'] = self.ai_prep_search_transform_parameters.to_map()

        if self.ai_redact_transform_parameters is not None:
            result['AiRedactTransformParameters'] = self.ai_redact_transform_parameters.to_map()

        if self.ai_sentiment_analysis_transform_parameters is not None:
            result['AiSentimentAnalysisTransformParameters'] = self.ai_sentiment_analysis_transform_parameters.to_map()

        if self.ai_summarize_transform_parameters is not None:
            result['AiSummarizeTransformParameters'] = self.ai_summarize_transform_parameters.to_map()

        if self.ai_translate_transform_parameters is not None:
            result['AiTranslateTransformParameters'] = self.ai_translate_transform_parameters.to_map()

        if self.arn is not None:
            result['Arn'] = self.arn

        if self.bai_lian_agent_transform_parameters is not None:
            result['BaiLianAgentTransformParameters'] = self.bai_lian_agent_transform_parameters.to_map()

        if self.dash_scope_transform_parameters is not None:
            result['DashScopeTransformParameters'] = self.dash_scope_transform_parameters.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AiChunkTransformParameters') is not None:
            temp_model = main_models.AiChunkTransformParameters()
            self.ai_chunk_transform_parameters = temp_model.from_map(m.get('AiChunkTransformParameters'))

        if m.get('AiClassifyTransformParameters') is not None:
            temp_model = main_models.AiClassifyTransformParameters()
            self.ai_classify_transform_parameters = temp_model.from_map(m.get('AiClassifyTransformParameters'))

        if m.get('AiEmbedTransformParameters') is not None:
            temp_model = main_models.AiEmbedTransformParameters()
            self.ai_embed_transform_parameters = temp_model.from_map(m.get('AiEmbedTransformParameters'))

        if m.get('AiExtractTransformParameters') is not None:
            temp_model = main_models.AiExtractTransformParameters()
            self.ai_extract_transform_parameters = temp_model.from_map(m.get('AiExtractTransformParameters'))

        if m.get('AiFilterTransformParameters') is not None:
            temp_model = main_models.AiFilterTransformParameters()
            self.ai_filter_transform_parameters = temp_model.from_map(m.get('AiFilterTransformParameters'))

        if m.get('AiPrepSearchTransformParameters') is not None:
            temp_model = main_models.AiPrepSearchTransformParameters()
            self.ai_prep_search_transform_parameters = temp_model.from_map(m.get('AiPrepSearchTransformParameters'))

        if m.get('AiRedactTransformParameters') is not None:
            temp_model = main_models.AiRedactTransformParameters()
            self.ai_redact_transform_parameters = temp_model.from_map(m.get('AiRedactTransformParameters'))

        if m.get('AiSentimentAnalysisTransformParameters') is not None:
            temp_model = main_models.AiSentimentAnalysisTransformParameters()
            self.ai_sentiment_analysis_transform_parameters = temp_model.from_map(m.get('AiSentimentAnalysisTransformParameters'))

        if m.get('AiSummarizeTransformParameters') is not None:
            temp_model = main_models.AiSummarizeTransformParameters()
            self.ai_summarize_transform_parameters = temp_model.from_map(m.get('AiSummarizeTransformParameters'))

        if m.get('AiTranslateTransformParameters') is not None:
            temp_model = main_models.AiTranslateTransformParameters()
            self.ai_translate_transform_parameters = temp_model.from_map(m.get('AiTranslateTransformParameters'))

        if m.get('Arn') is not None:
            self.arn = m.get('Arn')

        if m.get('BaiLianAgentTransformParameters') is not None:
            temp_model = main_models.BaiLianAgentTransformParameters()
            self.bai_lian_agent_transform_parameters = temp_model.from_map(m.get('BaiLianAgentTransformParameters'))

        if m.get('DashScopeTransformParameters') is not None:
            temp_model = main_models.DashScopeTransformParameters()
            self.dash_scope_transform_parameters = temp_model.from_map(m.get('DashScopeTransformParameters'))

        return self

class UpdateEventStreamingRequestSource(DaraModel):
    def __init__(
        self,
        source_apache_kafka_parameters: main_models.UpdateEventStreamingRequestSourceSourceApacheKafkaParameters = None,
        source_apache_rocket_mqcheckpoint_parameters: main_models.UpdateEventStreamingRequestSourceSourceApacheRocketMQCheckpointParameters = None,
        source_customized_kafka_connector_parameters: main_models.UpdateEventStreamingRequestSourceSourceCustomizedKafkaConnectorParameters = None,
        source_customized_kafka_parameters: main_models.UpdateEventStreamingRequestSourceSourceCustomizedKafkaParameters = None,
        source_dtsparameters: main_models.UpdateEventStreamingRequestSourceSourceDTSParameters = None,
        source_ding_talk_docs_parameters: main_models.SourceDingTalkDocsParameters = None,
        source_event_bus_parameters: main_models.UpdateEventStreamingRequestSourceSourceEventBusParameters = None,
        source_fei_shu_docs_parameters: main_models.SourceFeiShuDocsParameters = None,
        source_jdbcparameters: main_models.SourceJDBCParameters = None,
        source_kafka_parameters: main_models.UpdateEventStreamingRequestSourceSourceKafkaParameters = None,
        source_mnsparameters: main_models.UpdateEventStreamingRequestSourceSourceMNSParameters = None,
        source_mqttparameters: main_models.UpdateEventStreamingRequestSourceSourceMQTTParameters = None,
        source_my_sqlparameters: main_models.SourceMySQLParameters = None,
        source_ossparameters: main_models.UpdateEventStreamingRequestSourceSourceOSSParameters = None,
        source_open_source_rabbit_mqparameters: main_models.UpdateEventStreamingRequestSourceSourceOpenSourceRabbitMQParameters = None,
        source_postgre_sqlparameters: main_models.SourcePostgreSQLParameters = None,
        source_prometheus_parameters: main_models.UpdateEventStreamingRequestSourceSourcePrometheusParameters = None,
        source_rabbit_mqmeta_parameters: main_models.SourceRabbitMQMetaParameters = None,
        source_rabbit_mqmsg_sync_parameters: main_models.SourceRabbitMQMsgSyncParameters = None,
        source_rabbit_mqparameters: main_models.UpdateEventStreamingRequestSourceSourceRabbitMQParameters = None,
        source_rocket_mqcheckpoint_parameters: main_models.UpdateEventStreamingRequestSourceSourceRocketMQCheckpointParameters = None,
        source_rocket_mqparameters: main_models.UpdateEventStreamingRequestSourceSourceRocketMQParameters = None,
        source_slsparameters: main_models.UpdateEventStreamingRequestSourceSourceSLSParameters = None,
    ):
        # The parameter settings for open-source Kafka.
        self.source_apache_kafka_parameters = source_apache_kafka_parameters
        # The parameters for ApsaraMQ for RocketMQ checkpoint as the source.
        self.source_apache_rocket_mqcheckpoint_parameters = source_apache_rocket_mqcheckpoint_parameters
        # The custom Apache Kafka connector event source.
        self.source_customized_kafka_connector_parameters = source_customized_kafka_connector_parameters
        # The custom Kafka event source.
        self.source_customized_kafka_parameters = source_customized_kafka_parameters
        # The DTS event source.
        self.source_dtsparameters = source_dtsparameters
        # The configuration parameters when the event stream source is a DingTalk knowledge base. This parameter is passed only when the Source type is DingTalk knowledge base.
        self.source_ding_talk_docs_parameters = source_ding_talk_docs_parameters
        # The event bus source.
        self.source_event_bus_parameters = source_event_bus_parameters
        # The Lark document source parameters.
        self.source_fei_shu_docs_parameters = source_fei_shu_docs_parameters
        # The JDBC data source parameters.
        self.source_jdbcparameters = source_jdbcparameters
        # The parameters for ApsaraMQ for Kafka as the source.
        self.source_kafka_parameters = source_kafka_parameters
        # The parameters for Simple Message Queue (formerly MNS) as the source.
        self.source_mnsparameters = source_mnsparameters
        # The MQTT event source.
        self.source_mqttparameters = source_mqttparameters
        # The MySQL source.
        self.source_my_sqlparameters = source_my_sqlparameters
        # The OSS event source.
        self.source_ossparameters = source_ossparameters
        # The open-source RabbitMQ source.
        self.source_open_source_rabbit_mqparameters = source_open_source_rabbit_mqparameters
        # The PostgreSQL data source parameters.
        self.source_postgre_sqlparameters = source_postgre_sqlparameters
        # The Prometheus event source.
        self.source_prometheus_parameters = source_prometheus_parameters
        # The metadata source parameters for the message queue MSMQ for RabbitMQ.
        self.source_rabbit_mqmeta_parameters = source_rabbit_mqmeta_parameters
        # The message synchronization source parameters for the message queue MSMQ for RabbitMQ.
        self.source_rabbit_mqmsg_sync_parameters = source_rabbit_mqmsg_sync_parameters
        # The parameters for ApsaraMQ for RabbitMQ as the source.
        self.source_rabbit_mqparameters = source_rabbit_mqparameters
        # The parameters for ApsaraMQ for RocketMQ checkpoint as the source.
        self.source_rocket_mqcheckpoint_parameters = source_rocket_mqcheckpoint_parameters
        # The parameters for ApsaraMQ for RocketMQ as the source.
        self.source_rocket_mqparameters = source_rocket_mqparameters
        # The SLS event source.
        self.source_slsparameters = source_slsparameters

    def validate(self):
        if self.source_apache_kafka_parameters:
            self.source_apache_kafka_parameters.validate()
        if self.source_apache_rocket_mqcheckpoint_parameters:
            self.source_apache_rocket_mqcheckpoint_parameters.validate()
        if self.source_customized_kafka_connector_parameters:
            self.source_customized_kafka_connector_parameters.validate()
        if self.source_customized_kafka_parameters:
            self.source_customized_kafka_parameters.validate()
        if self.source_dtsparameters:
            self.source_dtsparameters.validate()
        if self.source_ding_talk_docs_parameters:
            self.source_ding_talk_docs_parameters.validate()
        if self.source_event_bus_parameters:
            self.source_event_bus_parameters.validate()
        if self.source_fei_shu_docs_parameters:
            self.source_fei_shu_docs_parameters.validate()
        if self.source_jdbcparameters:
            self.source_jdbcparameters.validate()
        if self.source_kafka_parameters:
            self.source_kafka_parameters.validate()
        if self.source_mnsparameters:
            self.source_mnsparameters.validate()
        if self.source_mqttparameters:
            self.source_mqttparameters.validate()
        if self.source_my_sqlparameters:
            self.source_my_sqlparameters.validate()
        if self.source_ossparameters:
            self.source_ossparameters.validate()
        if self.source_open_source_rabbit_mqparameters:
            self.source_open_source_rabbit_mqparameters.validate()
        if self.source_postgre_sqlparameters:
            self.source_postgre_sqlparameters.validate()
        if self.source_prometheus_parameters:
            self.source_prometheus_parameters.validate()
        if self.source_rabbit_mqmeta_parameters:
            self.source_rabbit_mqmeta_parameters.validate()
        if self.source_rabbit_mqmsg_sync_parameters:
            self.source_rabbit_mqmsg_sync_parameters.validate()
        if self.source_rabbit_mqparameters:
            self.source_rabbit_mqparameters.validate()
        if self.source_rocket_mqcheckpoint_parameters:
            self.source_rocket_mqcheckpoint_parameters.validate()
        if self.source_rocket_mqparameters:
            self.source_rocket_mqparameters.validate()
        if self.source_slsparameters:
            self.source_slsparameters.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.source_apache_kafka_parameters is not None:
            result['SourceApacheKafkaParameters'] = self.source_apache_kafka_parameters.to_map()

        if self.source_apache_rocket_mqcheckpoint_parameters is not None:
            result['SourceApacheRocketMQCheckpointParameters'] = self.source_apache_rocket_mqcheckpoint_parameters.to_map()

        if self.source_customized_kafka_connector_parameters is not None:
            result['SourceCustomizedKafkaConnectorParameters'] = self.source_customized_kafka_connector_parameters.to_map()

        if self.source_customized_kafka_parameters is not None:
            result['SourceCustomizedKafkaParameters'] = self.source_customized_kafka_parameters.to_map()

        if self.source_dtsparameters is not None:
            result['SourceDTSParameters'] = self.source_dtsparameters.to_map()

        if self.source_ding_talk_docs_parameters is not None:
            result['SourceDingTalkDocsParameters'] = self.source_ding_talk_docs_parameters.to_map()

        if self.source_event_bus_parameters is not None:
            result['SourceEventBusParameters'] = self.source_event_bus_parameters.to_map()

        if self.source_fei_shu_docs_parameters is not None:
            result['SourceFeiShuDocsParameters'] = self.source_fei_shu_docs_parameters.to_map()

        if self.source_jdbcparameters is not None:
            result['SourceJDBCParameters'] = self.source_jdbcparameters.to_map()

        if self.source_kafka_parameters is not None:
            result['SourceKafkaParameters'] = self.source_kafka_parameters.to_map()

        if self.source_mnsparameters is not None:
            result['SourceMNSParameters'] = self.source_mnsparameters.to_map()

        if self.source_mqttparameters is not None:
            result['SourceMQTTParameters'] = self.source_mqttparameters.to_map()

        if self.source_my_sqlparameters is not None:
            result['SourceMySQLParameters'] = self.source_my_sqlparameters.to_map()

        if self.source_ossparameters is not None:
            result['SourceOSSParameters'] = self.source_ossparameters.to_map()

        if self.source_open_source_rabbit_mqparameters is not None:
            result['SourceOpenSourceRabbitMQParameters'] = self.source_open_source_rabbit_mqparameters.to_map()

        if self.source_postgre_sqlparameters is not None:
            result['SourcePostgreSQLParameters'] = self.source_postgre_sqlparameters.to_map()

        if self.source_prometheus_parameters is not None:
            result['SourcePrometheusParameters'] = self.source_prometheus_parameters.to_map()

        if self.source_rabbit_mqmeta_parameters is not None:
            result['SourceRabbitMQMetaParameters'] = self.source_rabbit_mqmeta_parameters.to_map()

        if self.source_rabbit_mqmsg_sync_parameters is not None:
            result['SourceRabbitMQMsgSyncParameters'] = self.source_rabbit_mqmsg_sync_parameters.to_map()

        if self.source_rabbit_mqparameters is not None:
            result['SourceRabbitMQParameters'] = self.source_rabbit_mqparameters.to_map()

        if self.source_rocket_mqcheckpoint_parameters is not None:
            result['SourceRocketMQCheckpointParameters'] = self.source_rocket_mqcheckpoint_parameters.to_map()

        if self.source_rocket_mqparameters is not None:
            result['SourceRocketMQParameters'] = self.source_rocket_mqparameters.to_map()

        if self.source_slsparameters is not None:
            result['SourceSLSParameters'] = self.source_slsparameters.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('SourceApacheKafkaParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSourceSourceApacheKafkaParameters()
            self.source_apache_kafka_parameters = temp_model.from_map(m.get('SourceApacheKafkaParameters'))

        if m.get('SourceApacheRocketMQCheckpointParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSourceSourceApacheRocketMQCheckpointParameters()
            self.source_apache_rocket_mqcheckpoint_parameters = temp_model.from_map(m.get('SourceApacheRocketMQCheckpointParameters'))

        if m.get('SourceCustomizedKafkaConnectorParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSourceSourceCustomizedKafkaConnectorParameters()
            self.source_customized_kafka_connector_parameters = temp_model.from_map(m.get('SourceCustomizedKafkaConnectorParameters'))

        if m.get('SourceCustomizedKafkaParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSourceSourceCustomizedKafkaParameters()
            self.source_customized_kafka_parameters = temp_model.from_map(m.get('SourceCustomizedKafkaParameters'))

        if m.get('SourceDTSParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSourceSourceDTSParameters()
            self.source_dtsparameters = temp_model.from_map(m.get('SourceDTSParameters'))

        if m.get('SourceDingTalkDocsParameters') is not None:
            temp_model = main_models.SourceDingTalkDocsParameters()
            self.source_ding_talk_docs_parameters = temp_model.from_map(m.get('SourceDingTalkDocsParameters'))

        if m.get('SourceEventBusParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSourceSourceEventBusParameters()
            self.source_event_bus_parameters = temp_model.from_map(m.get('SourceEventBusParameters'))

        if m.get('SourceFeiShuDocsParameters') is not None:
            temp_model = main_models.SourceFeiShuDocsParameters()
            self.source_fei_shu_docs_parameters = temp_model.from_map(m.get('SourceFeiShuDocsParameters'))

        if m.get('SourceJDBCParameters') is not None:
            temp_model = main_models.SourceJDBCParameters()
            self.source_jdbcparameters = temp_model.from_map(m.get('SourceJDBCParameters'))

        if m.get('SourceKafkaParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSourceSourceKafkaParameters()
            self.source_kafka_parameters = temp_model.from_map(m.get('SourceKafkaParameters'))

        if m.get('SourceMNSParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSourceSourceMNSParameters()
            self.source_mnsparameters = temp_model.from_map(m.get('SourceMNSParameters'))

        if m.get('SourceMQTTParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSourceSourceMQTTParameters()
            self.source_mqttparameters = temp_model.from_map(m.get('SourceMQTTParameters'))

        if m.get('SourceMySQLParameters') is not None:
            temp_model = main_models.SourceMySQLParameters()
            self.source_my_sqlparameters = temp_model.from_map(m.get('SourceMySQLParameters'))

        if m.get('SourceOSSParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSourceSourceOSSParameters()
            self.source_ossparameters = temp_model.from_map(m.get('SourceOSSParameters'))

        if m.get('SourceOpenSourceRabbitMQParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSourceSourceOpenSourceRabbitMQParameters()
            self.source_open_source_rabbit_mqparameters = temp_model.from_map(m.get('SourceOpenSourceRabbitMQParameters'))

        if m.get('SourcePostgreSQLParameters') is not None:
            temp_model = main_models.SourcePostgreSQLParameters()
            self.source_postgre_sqlparameters = temp_model.from_map(m.get('SourcePostgreSQLParameters'))

        if m.get('SourcePrometheusParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSourceSourcePrometheusParameters()
            self.source_prometheus_parameters = temp_model.from_map(m.get('SourcePrometheusParameters'))

        if m.get('SourceRabbitMQMetaParameters') is not None:
            temp_model = main_models.SourceRabbitMQMetaParameters()
            self.source_rabbit_mqmeta_parameters = temp_model.from_map(m.get('SourceRabbitMQMetaParameters'))

        if m.get('SourceRabbitMQMsgSyncParameters') is not None:
            temp_model = main_models.SourceRabbitMQMsgSyncParameters()
            self.source_rabbit_mqmsg_sync_parameters = temp_model.from_map(m.get('SourceRabbitMQMsgSyncParameters'))

        if m.get('SourceRabbitMQParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSourceSourceRabbitMQParameters()
            self.source_rabbit_mqparameters = temp_model.from_map(m.get('SourceRabbitMQParameters'))

        if m.get('SourceRocketMQCheckpointParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSourceSourceRocketMQCheckpointParameters()
            self.source_rocket_mqcheckpoint_parameters = temp_model.from_map(m.get('SourceRocketMQCheckpointParameters'))

        if m.get('SourceRocketMQParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSourceSourceRocketMQParameters()
            self.source_rocket_mqparameters = temp_model.from_map(m.get('SourceRocketMQParameters'))

        if m.get('SourceSLSParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSourceSourceSLSParameters()
            self.source_slsparameters = temp_model.from_map(m.get('SourceSLSParameters'))

        return self

class UpdateEventStreamingRequestSourceSourceSLSParameters(DaraModel):
    def __init__(
        self,
        role_name: str = None,
    ):
        # When authorizing EventBridge to use this role to read SLS log content, the following conditions must be met: When creating the role for the service in the Resource Access Management (RAM) console, you must select Alibaba Cloud Service and set the trusted service to EventBridge.
        self.role_name = role_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.role_name is not None:
            result['RoleName'] = self.role_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RoleName') is not None:
            self.role_name = m.get('RoleName')

        return self

class UpdateEventStreamingRequestSourceSourceRocketMQParameters(DaraModel):
    def __init__(
        self,
        auth_type: str = None,
        body_data_type: str = None,
        filter_sql: str = None,
        filter_type: str = None,
        group_id: str = None,
        instance_endpoint: str = None,
        instance_id: str = None,
        instance_network: str = None,
        instance_password: str = None,
        instance_security_group_id: str = None,
        instance_type: str = None,
        instance_username: str = None,
        instance_vswitch_ids: str = None,
        instance_vpc_id: str = None,
        network: str = None,
        offset: str = None,
        region_id: str = None,
        security_group_id: str = None,
        tag: str = None,
        timestamp: int = None,
        topic: str = None,
        v_switch_ids: str = None,
        vpc_id: str = None,
    ):
        # The authentication type.
        self.auth_type = auth_type
        # The message encoding format. Valid values:
        # 
        # - Json
        # - Text
        # - Binary
        self.body_data_type = body_data_type
        # The SQL filter statement.
        self.filter_sql = filter_sql
        # The message filtering type.
        self.filter_type = filter_type
        # The group ID of the ApsaraMQ for RocketMQ instance.
        self.group_id = group_id
        # The endpoint of the instance.
        self.instance_endpoint = instance_endpoint
        # The instance ID of the ApsaraMQ for RocketMQ instance.
        self.instance_id = instance_id
        # The network information of the instance. Valid values:
        # 
        # PublicNetwork
        # PrivateNetwork.
        self.instance_network = instance_network
        # The password of the instance.
        self.instance_password = instance_password
        # The security group information of the instance.
        self.instance_security_group_id = instance_security_group_id
        # The instance type. Valid values:
        # - Cloud_4 (default): Alibaba Cloud ApsaraMQ for RocketMQ 4.0 instance
        # - Cloud_5: Alibaba Cloud ApsaraMQ for RocketMQ 5.0 instance
        # - SelfBuilt: Self-managed Apache RocketMQ instance
        self.instance_type = instance_type
        # The username of the instance.
        self.instance_username = instance_username
        # The vSwitch information of the instance.
        self.instance_vswitch_ids = instance_vswitch_ids
        # The VPC information of the instance.
        self.instance_vpc_id = instance_vpc_id
        # The network type. Valid values:
        # 
        # - PublicNetwork
        # - PrivateNetwork
        self.network = network
        # The consumption offset of the message. Valid values:
        # - CONSUMEFROMLASTOFFSET: Consumes messages from the latest offset.
        # - CONSUMEFROMFIRSTOFFSET: Consumes messages from the earliest offset.
        # - CONSUMEFROMTIMESTAMP: Consumes messages from the offset at a specified point in time.
        # 
        # Default value: CONSUMEFROMLAST_OFFSET.
        self.offset = offset
        # The region ID of the ApsaraMQ for RocketMQ instance.
        self.region_id = region_id
        # The security group ID.
        self.security_group_id = security_group_id
        # The filter tag of the message.
        self.tag = tag
        # The timestamp. This parameter is valid only when the Offset parameter is set to CONSUMEFROMTIMESTAMP.
        self.timestamp = timestamp
        # The topic name.
        self.topic = topic
        # The vSwitch ID.
        self.v_switch_ids = v_switch_ids
        # The VPC ID of the instance.
        self.vpc_id = vpc_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auth_type is not None:
            result['AuthType'] = self.auth_type

        if self.body_data_type is not None:
            result['BodyDataType'] = self.body_data_type

        if self.filter_sql is not None:
            result['FilterSql'] = self.filter_sql

        if self.filter_type is not None:
            result['FilterType'] = self.filter_type

        if self.group_id is not None:
            result['GroupID'] = self.group_id

        if self.instance_endpoint is not None:
            result['InstanceEndpoint'] = self.instance_endpoint

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.instance_network is not None:
            result['InstanceNetwork'] = self.instance_network

        if self.instance_password is not None:
            result['InstancePassword'] = self.instance_password

        if self.instance_security_group_id is not None:
            result['InstanceSecurityGroupId'] = self.instance_security_group_id

        if self.instance_type is not None:
            result['InstanceType'] = self.instance_type

        if self.instance_username is not None:
            result['InstanceUsername'] = self.instance_username

        if self.instance_vswitch_ids is not None:
            result['InstanceVSwitchIds'] = self.instance_vswitch_ids

        if self.instance_vpc_id is not None:
            result['InstanceVpcId'] = self.instance_vpc_id

        if self.network is not None:
            result['Network'] = self.network

        if self.offset is not None:
            result['Offset'] = self.offset

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.security_group_id is not None:
            result['SecurityGroupId'] = self.security_group_id

        if self.tag is not None:
            result['Tag'] = self.tag

        if self.timestamp is not None:
            result['Timestamp'] = self.timestamp

        if self.topic is not None:
            result['Topic'] = self.topic

        if self.v_switch_ids is not None:
            result['VSwitchIds'] = self.v_switch_ids

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuthType') is not None:
            self.auth_type = m.get('AuthType')

        if m.get('BodyDataType') is not None:
            self.body_data_type = m.get('BodyDataType')

        if m.get('FilterSql') is not None:
            self.filter_sql = m.get('FilterSql')

        if m.get('FilterType') is not None:
            self.filter_type = m.get('FilterType')

        if m.get('GroupID') is not None:
            self.group_id = m.get('GroupID')

        if m.get('InstanceEndpoint') is not None:
            self.instance_endpoint = m.get('InstanceEndpoint')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('InstanceNetwork') is not None:
            self.instance_network = m.get('InstanceNetwork')

        if m.get('InstancePassword') is not None:
            self.instance_password = m.get('InstancePassword')

        if m.get('InstanceSecurityGroupId') is not None:
            self.instance_security_group_id = m.get('InstanceSecurityGroupId')

        if m.get('InstanceType') is not None:
            self.instance_type = m.get('InstanceType')

        if m.get('InstanceUsername') is not None:
            self.instance_username = m.get('InstanceUsername')

        if m.get('InstanceVSwitchIds') is not None:
            self.instance_vswitch_ids = m.get('InstanceVSwitchIds')

        if m.get('InstanceVpcId') is not None:
            self.instance_vpc_id = m.get('InstanceVpcId')

        if m.get('Network') is not None:
            self.network = m.get('Network')

        if m.get('Offset') is not None:
            self.offset = m.get('Offset')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('SecurityGroupId') is not None:
            self.security_group_id = m.get('SecurityGroupId')

        if m.get('Tag') is not None:
            self.tag = m.get('Tag')

        if m.get('Timestamp') is not None:
            self.timestamp = m.get('Timestamp')

        if m.get('Topic') is not None:
            self.topic = m.get('Topic')

        if m.get('VSwitchIds') is not None:
            self.v_switch_ids = m.get('VSwitchIds')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        return self

class UpdateEventStreamingRequestSourceSourceRocketMQCheckpointParameters(DaraModel):
    def __init__(
        self,
        instance_id: str = None,
        instance_type: str = None,
        region_id: str = None,
        topics: List[str] = None,
    ):
        # The instance ID of the ApsaraMQ for RocketMQ instance.
        self.instance_id = instance_id
        # The type of the ApsaraMQ for RocketMQ instance.
        self.instance_type = instance_type
        # The region ID.
        self.region_id = region_id
        # The topics of the ApsaraMQ for RocketMQ instance.
        self.topics = topics

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.instance_type is not None:
            result['InstanceType'] = self.instance_type

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.topics is not None:
            result['Topics'] = self.topics

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('InstanceType') is not None:
            self.instance_type = m.get('InstanceType')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('Topics') is not None:
            self.topics = m.get('Topics')

        return self

class UpdateEventStreamingRequestSourceSourceRabbitMQParameters(DaraModel):
    def __init__(
        self,
        instance_id: str = None,
        network_type: str = None,
        queue_name: str = None,
        region_id: str = None,
        security_group_id: str = None,
        v_switch_ids: str = None,
        virtual_host_name: str = None,
        vpc_id: str = None,
    ):
        # The instance ID of the ApsaraMQ for RabbitMQ instance.
        self.instance_id = instance_id
        # The network type used to connect to the source ApsaraMQ for RabbitMQ instance. Valid values: PublicNetwork (Internet) and PrivateNetwork (VPC). If you use PrivateNetwork, you must also configure VpcId, VSwitchIds, and SecurityGroupId. When updating the event stream, if you want to retain the original private network configuration, you must pass these network parameters at the same time.
        self.network_type = network_type
        # The name of the queue in the ApsaraMQ for RabbitMQ instance.
        self.queue_name = queue_name
        # The region ID.
        self.region_id = region_id
        # The security group ID used to connect to the source ApsaraMQ for RabbitMQ instance. This parameter is required when NetworkType is set to PrivateNetwork.
        self.security_group_id = security_group_id
        # The vSwitch IDs used to connect to the source ApsaraMQ for RabbitMQ instance. Separate multiple vSwitch IDs with commas (,). This parameter is required when NetworkType is set to PrivateNetwork.
        self.v_switch_ids = v_switch_ids
        # The name of the vhost in the ApsaraMQ for RabbitMQ instance.
        self.virtual_host_name = virtual_host_name
        # The VPC ID of the source ApsaraMQ for RabbitMQ instance. This parameter is required when NetworkType is set to PrivateNetwork.
        self.vpc_id = vpc_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.network_type is not None:
            result['NetworkType'] = self.network_type

        if self.queue_name is not None:
            result['QueueName'] = self.queue_name

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.security_group_id is not None:
            result['SecurityGroupId'] = self.security_group_id

        if self.v_switch_ids is not None:
            result['VSwitchIds'] = self.v_switch_ids

        if self.virtual_host_name is not None:
            result['VirtualHostName'] = self.virtual_host_name

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('NetworkType') is not None:
            self.network_type = m.get('NetworkType')

        if m.get('QueueName') is not None:
            self.queue_name = m.get('QueueName')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('SecurityGroupId') is not None:
            self.security_group_id = m.get('SecurityGroupId')

        if m.get('VSwitchIds') is not None:
            self.v_switch_ids = m.get('VSwitchIds')

        if m.get('VirtualHostName') is not None:
            self.virtual_host_name = m.get('VirtualHostName')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        return self

class UpdateEventStreamingRequestSourceSourcePrometheusParameters(DaraModel):
    def __init__(
        self,
        cluster_id: str = None,
        data_type: str = None,
        external_labels: str = None,
        labels: str = None,
        region_id: str = None,
        role_name: str = None,
    ):
        # The cluster ID.
        self.cluster_id = cluster_id
        # The data type.
        self.data_type = data_type
        # The external labels attached to the event stream.
        self.external_labels = external_labels
        # The labels.
        self.labels = labels
        # The region ID of the instance.
        self.region_id = region_id
        # The name of the task role.
        self.role_name = role_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cluster_id is not None:
            result['ClusterId'] = self.cluster_id

        if self.data_type is not None:
            result['DataType'] = self.data_type

        if self.external_labels is not None:
            result['ExternalLabels'] = self.external_labels

        if self.labels is not None:
            result['Labels'] = self.labels

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.role_name is not None:
            result['RoleName'] = self.role_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClusterId') is not None:
            self.cluster_id = m.get('ClusterId')

        if m.get('DataType') is not None:
            self.data_type = m.get('DataType')

        if m.get('ExternalLabels') is not None:
            self.external_labels = m.get('ExternalLabels')

        if m.get('Labels') is not None:
            self.labels = m.get('Labels')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('RoleName') is not None:
            self.role_name = m.get('RoleName')

        return self

class UpdateEventStreamingRequestSourceSourceOpenSourceRabbitMQParameters(DaraModel):
    def __init__(
        self,
        auth_type: str = None,
        body_data_type: str = None,
        endpoint: str = None,
        network_type: str = None,
        password: str = None,
        queue_name: str = None,
        security_group_id: str = None,
        username: str = None,
        v_switch_ids: str = None,
        virtual_host_name: str = None,
        vpc_id: str = None,
    ):
        # The authentication type.
        self.auth_type = auth_type
        # The data type of the message body.
        self.body_data_type = body_data_type
        # The endpoint of the instance.
        self.endpoint = endpoint
        # The network type. Valid values:
        # 
        # - PublicNetwork
        # - PrivateNetwork
        self.network_type = network_type
        # The password used to connect to the open-source RabbitMQ instance.
        self.password = password
        # The queue name of the open-source RabbitMQ instance.
        self.queue_name = queue_name
        # The security group ID.
        self.security_group_id = security_group_id
        # The username used to connect to the open-source RabbitMQ instance.
        self.username = username
        # The vSwitch ID.
        self.v_switch_ids = v_switch_ids
        # The vhost name of the open-source RabbitMQ instance.
        self.virtual_host_name = virtual_host_name
        # The ID of the VPC.
        self.vpc_id = vpc_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auth_type is not None:
            result['AuthType'] = self.auth_type

        if self.body_data_type is not None:
            result['BodyDataType'] = self.body_data_type

        if self.endpoint is not None:
            result['Endpoint'] = self.endpoint

        if self.network_type is not None:
            result['NetworkType'] = self.network_type

        if self.password is not None:
            result['Password'] = self.password

        if self.queue_name is not None:
            result['QueueName'] = self.queue_name

        if self.security_group_id is not None:
            result['SecurityGroupId'] = self.security_group_id

        if self.username is not None:
            result['Username'] = self.username

        if self.v_switch_ids is not None:
            result['VSwitchIds'] = self.v_switch_ids

        if self.virtual_host_name is not None:
            result['VirtualHostName'] = self.virtual_host_name

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuthType') is not None:
            self.auth_type = m.get('AuthType')

        if m.get('BodyDataType') is not None:
            self.body_data_type = m.get('BodyDataType')

        if m.get('Endpoint') is not None:
            self.endpoint = m.get('Endpoint')

        if m.get('NetworkType') is not None:
            self.network_type = m.get('NetworkType')

        if m.get('Password') is not None:
            self.password = m.get('Password')

        if m.get('QueueName') is not None:
            self.queue_name = m.get('QueueName')

        if m.get('SecurityGroupId') is not None:
            self.security_group_id = m.get('SecurityGroupId')

        if m.get('Username') is not None:
            self.username = m.get('Username')

        if m.get('VSwitchIds') is not None:
            self.v_switch_ids = m.get('VSwitchIds')

        if m.get('VirtualHostName') is not None:
            self.virtual_host_name = m.get('VirtualHostName')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        return self

class UpdateEventStreamingRequestSourceSourceOSSParameters(DaraModel):
    def __init__(
        self,
        bucket_name: str = None,
        delimiter: str = None,
        file_extensions: List[str] = None,
        load_format: str = None,
        load_mode: str = None,
        prefix: str = None,
        role_name: str = None,
    ):
        # The name of the OSS bucket.
        self.bucket_name = bucket_name
        # The delimiter. In chunk loading mode, this delimiter is used as the chunk identifier for text. Default value: 
        #  (line break).
        self.delimiter = delimiter
        # The file extension whitelist.
        self.file_extensions = file_extensions
        # The document loader.
        self.load_format = load_format
        # The data loading mode. Valid values: single and element. A value of single indicates single-document loading, and a value of element indicates chunk loading. Default value: single.
        self.load_mode = load_mode
        # The file path prefix.
        self.prefix = prefix
        # The name of the RAM role that grants authorization to the event bus EventBridge to read OSS files. The role must have at least read-only permissions on OSS.
        self.role_name = role_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bucket_name is not None:
            result['BucketName'] = self.bucket_name

        if self.delimiter is not None:
            result['Delimiter'] = self.delimiter

        if self.file_extensions is not None:
            result['FileExtensions'] = self.file_extensions

        if self.load_format is not None:
            result['LoadFormat'] = self.load_format

        if self.load_mode is not None:
            result['LoadMode'] = self.load_mode

        if self.prefix is not None:
            result['Prefix'] = self.prefix

        if self.role_name is not None:
            result['RoleName'] = self.role_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BucketName') is not None:
            self.bucket_name = m.get('BucketName')

        if m.get('Delimiter') is not None:
            self.delimiter = m.get('Delimiter')

        if m.get('FileExtensions') is not None:
            self.file_extensions = m.get('FileExtensions')

        if m.get('LoadFormat') is not None:
            self.load_format = m.get('LoadFormat')

        if m.get('LoadMode') is not None:
            self.load_mode = m.get('LoadMode')

        if m.get('Prefix') is not None:
            self.prefix = m.get('Prefix')

        if m.get('RoleName') is not None:
            self.role_name = m.get('RoleName')

        return self

class UpdateEventStreamingRequestSourceSourceMQTTParameters(DaraModel):
    def __init__(
        self,
        body_data_type: str = None,
        instance_id: str = None,
        network_type: str = None,
        region_id: str = None,
        security_group_id: str = None,
        topic: str = None,
        v_switch_ids: str = None,
        vpc_id: str = None,
    ):
        # The message encoding format. Valid values:
        # - JSON
        # - Text
        # - Binary
        self.body_data_type = body_data_type
        # The instance ID.
        self.instance_id = instance_id
        # The network type.
        self.network_type = network_type
        # The region ID.
        self.region_id = region_id
        # The security group ID.
        self.security_group_id = security_group_id
        # The topic name.
        self.topic = topic
        # The vSwitch IDs.
        self.v_switch_ids = v_switch_ids
        # The ID of the VPC.
        self.vpc_id = vpc_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body_data_type is not None:
            result['BodyDataType'] = self.body_data_type

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.network_type is not None:
            result['NetworkType'] = self.network_type

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.security_group_id is not None:
            result['SecurityGroupId'] = self.security_group_id

        if self.topic is not None:
            result['Topic'] = self.topic

        if self.v_switch_ids is not None:
            result['VSwitchIds'] = self.v_switch_ids

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BodyDataType') is not None:
            self.body_data_type = m.get('BodyDataType')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('NetworkType') is not None:
            self.network_type = m.get('NetworkType')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('SecurityGroupId') is not None:
            self.security_group_id = m.get('SecurityGroupId')

        if m.get('Topic') is not None:
            self.topic = m.get('Topic')

        if m.get('VSwitchIds') is not None:
            self.v_switch_ids = m.get('VSwitchIds')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        return self

class UpdateEventStreamingRequestSourceSourceMNSParameters(DaraModel):
    def __init__(
        self,
        is_base_64decode: bool = None,
        queue_name: str = None,
        region_id: str = None,
    ):
        # Specifies whether to enable Base64 encoding. Default value: true.
        self.is_base_64decode = is_base_64decode
        # The queue name.
        self.queue_name = queue_name
        # The region ID.
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.is_base_64decode is not None:
            result['IsBase64Decode'] = self.is_base_64decode

        if self.queue_name is not None:
            result['QueueName'] = self.queue_name

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IsBase64Decode') is not None:
            self.is_base_64decode = m.get('IsBase64Decode')

        if m.get('QueueName') is not None:
            self.queue_name = m.get('QueueName')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

class UpdateEventStreamingRequestSourceSourceKafkaParameters(DaraModel):
    def __init__(
        self,
        consumer_group: str = None,
        instance_id: str = None,
        network: str = None,
        offset_reset: str = None,
        region_id: str = None,
        security_group_id: str = None,
        topic: str = None,
        v_switch_ids: str = None,
        value_data_type: str = None,
        vpc_id: str = None,
    ):
        # The group ID of the consumer that subscribes to the topic.
        self.consumer_group = consumer_group
        # The instance ID.
        self.instance_id = instance_id
        # The network configuration. Default value: Default. For a VPC network, the value is PublicNetwork.
        self.network = network
        # The offset.
        self.offset_reset = offset_reset
        # The region ID.
        self.region_id = region_id
        # The security group ID.
        self.security_group_id = security_group_id
        # The topic name.
        self.topic = topic
        # The vSwitch ID.
        self.v_switch_ids = v_switch_ids
        # The encoding and decoding parameter. Valid values:
        #   a. Json: The existing logic. Bytes are decoded into character strings by using UTF-8 and parsed as JSON.
        #   b. Text: Bytes are decoded into character strings by using UTF-8 and directly placed in the payload.
        #   c. Binary: Bytes are encoded into character strings by using Base64 encoding and placed in the payload.
        self.value_data_type = value_data_type
        # The VPC ID.
        self.vpc_id = vpc_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.consumer_group is not None:
            result['ConsumerGroup'] = self.consumer_group

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.network is not None:
            result['Network'] = self.network

        if self.offset_reset is not None:
            result['OffsetReset'] = self.offset_reset

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.security_group_id is not None:
            result['SecurityGroupId'] = self.security_group_id

        if self.topic is not None:
            result['Topic'] = self.topic

        if self.v_switch_ids is not None:
            result['VSwitchIds'] = self.v_switch_ids

        if self.value_data_type is not None:
            result['ValueDataType'] = self.value_data_type

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConsumerGroup') is not None:
            self.consumer_group = m.get('ConsumerGroup')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('Network') is not None:
            self.network = m.get('Network')

        if m.get('OffsetReset') is not None:
            self.offset_reset = m.get('OffsetReset')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('SecurityGroupId') is not None:
            self.security_group_id = m.get('SecurityGroupId')

        if m.get('Topic') is not None:
            self.topic = m.get('Topic')

        if m.get('VSwitchIds') is not None:
            self.v_switch_ids = m.get('VSwitchIds')

        if m.get('ValueDataType') is not None:
            self.value_data_type = m.get('ValueDataType')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        return self

class UpdateEventStreamingRequestSourceSourceEventBusParameters(DaraModel):
    def __init__(
        self,
        event_bus_name: str = None,
        event_rule_name: str = None,
    ):
        # The name of the event bus.
        self.event_bus_name = event_bus_name
        # The name of the event rule.
        self.event_rule_name = event_rule_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.event_bus_name is not None:
            result['EventBusName'] = self.event_bus_name

        if self.event_rule_name is not None:
            result['EventRuleName'] = self.event_rule_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EventBusName') is not None:
            self.event_bus_name = m.get('EventBusName')

        if m.get('EventRuleName') is not None:
            self.event_rule_name = m.get('EventRuleName')

        return self

class UpdateEventStreamingRequestSourceSourceDTSParameters(DaraModel):
    def __init__(
        self,
        broker_url: str = None,
        init_check_point: int = None,
        password: str = None,
        sid: str = None,
        task_id: str = None,
        topic: str = None,
        username: str = None,
    ):
        # The network address and port number of the data subscription channel.
        self.broker_url = broker_url
        # The consumption checkpoint, which is the timestamp when the SDK client consumes the first data record. The value is a UNIX timestamp.
        self.init_check_point = init_check_point
        # The password of the consumer group account.
        self.password = password
        # The consumer group ID.
        self.sid = sid
        # The task ID.
        self.task_id = task_id
        # The subscription topic of the data subscription channel.
        self.topic = topic
        # The username of the consumer group.
        self.username = username

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.broker_url is not None:
            result['BrokerUrl'] = self.broker_url

        if self.init_check_point is not None:
            result['InitCheckPoint'] = self.init_check_point

        if self.password is not None:
            result['Password'] = self.password

        if self.sid is not None:
            result['Sid'] = self.sid

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.topic is not None:
            result['Topic'] = self.topic

        if self.username is not None:
            result['Username'] = self.username

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BrokerUrl') is not None:
            self.broker_url = m.get('BrokerUrl')

        if m.get('InitCheckPoint') is not None:
            self.init_check_point = m.get('InitCheckPoint')

        if m.get('Password') is not None:
            self.password = m.get('Password')

        if m.get('Sid') is not None:
            self.sid = m.get('Sid')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('Topic') is not None:
            self.topic = m.get('Topic')

        if m.get('Username') is not None:
            self.username = m.get('Username')

        return self

class UpdateEventStreamingRequestSourceSourceCustomizedKafkaParameters(DaraModel):
    def __init__(
        self,
        instance_id: str = None,
    ):
        # The instance ID of Message Queue for Apache Kafka.
        self.instance_id = instance_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        return self

class UpdateEventStreamingRequestSourceSourceCustomizedKafkaConnectorParameters(DaraModel):
    def __init__(
        self,
        connector_package_url: str = None,
        connector_parameters: main_models.UpdateEventStreamingRequestSourceSourceCustomizedKafkaConnectorParametersConnectorParameters = None,
        worker_parameters: Dict[str, Any] = None,
    ):
        # The download URL of the OSS resource ZIP package.
        self.connector_package_url = connector_package_url
        # The connector parameters.
        self.connector_parameters = connector_parameters
        # The instance configuration.
        self.worker_parameters = worker_parameters

    def validate(self):
        if self.connector_parameters:
            self.connector_parameters.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.connector_package_url is not None:
            result['ConnectorPackageUrl'] = self.connector_package_url

        if self.connector_parameters is not None:
            result['ConnectorParameters'] = self.connector_parameters.to_map()

        if self.worker_parameters is not None:
            result['WorkerParameters'] = self.worker_parameters

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConnectorPackageUrl') is not None:
            self.connector_package_url = m.get('ConnectorPackageUrl')

        if m.get('ConnectorParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSourceSourceCustomizedKafkaConnectorParametersConnectorParameters()
            self.connector_parameters = temp_model.from_map(m.get('ConnectorParameters'))

        if m.get('WorkerParameters') is not None:
            self.worker_parameters = m.get('WorkerParameters')

        return self

class UpdateEventStreamingRequestSourceSourceCustomizedKafkaConnectorParametersConnectorParameters(DaraModel):
    def __init__(
        self,
        config: Dict[str, Any] = None,
        name: str = None,
    ):
        # The connector configuration.
        self.config = config
        # The connector name.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.config is not None:
            result['Config'] = self.config

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Config') is not None:
            self.config = m.get('Config')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

class UpdateEventStreamingRequestSourceSourceApacheRocketMQCheckpointParameters(DaraModel):
    def __init__(
        self,
        instance_endpoint: str = None,
        instance_password: str = None,
        instance_username: str = None,
        network_type: str = None,
        region_id: str = None,
        security_group_id: str = None,
        topics: List[str] = None,
        v_switch_id: str = None,
        vpc_id: str = None,
    ):
        # The endpoint of the Apache RocketMQ instance.
        self.instance_endpoint = instance_endpoint
        # The password of the Apache RocketMQ instance.
        self.instance_password = instance_password
        # The username of the Apache RocketMQ instance.
        self.instance_username = instance_username
        # The network type. Valid values:
        # 
        # - PublicNetwork
        # - PrivateNetwork
        self.network_type = network_type
        # The region ID.
        self.region_id = region_id
        # The security group ID.
        self.security_group_id = security_group_id
        # The topics of the Apache RocketMQ instance.
        self.topics = topics
        # The vSwitch ID.
        self.v_switch_id = v_switch_id
        # The ID of the VPC.
        self.vpc_id = vpc_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.instance_endpoint is not None:
            result['InstanceEndpoint'] = self.instance_endpoint

        if self.instance_password is not None:
            result['InstancePassword'] = self.instance_password

        if self.instance_username is not None:
            result['InstanceUsername'] = self.instance_username

        if self.network_type is not None:
            result['NetworkType'] = self.network_type

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.security_group_id is not None:
            result['SecurityGroupId'] = self.security_group_id

        if self.topics is not None:
            result['Topics'] = self.topics

        if self.v_switch_id is not None:
            result['VSwitchId'] = self.v_switch_id

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InstanceEndpoint') is not None:
            self.instance_endpoint = m.get('InstanceEndpoint')

        if m.get('InstancePassword') is not None:
            self.instance_password = m.get('InstancePassword')

        if m.get('InstanceUsername') is not None:
            self.instance_username = m.get('InstanceUsername')

        if m.get('NetworkType') is not None:
            self.network_type = m.get('NetworkType')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('SecurityGroupId') is not None:
            self.security_group_id = m.get('SecurityGroupId')

        if m.get('Topics') is not None:
            self.topics = m.get('Topics')

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        return self

class UpdateEventStreamingRequestSourceSourceApacheKafkaParameters(DaraModel):
    def __init__(
        self,
        bootstraps: str = None,
        consumer_group: str = None,
        network_type: str = None,
        offset_reset: str = None,
        sasl_mechanism: str = None,
        sasl_password: str = None,
        sasl_user: str = None,
        security_group_id: str = None,
        security_protocol: str = None,
        ssl_key_password: str = None,
        ssl_keystore_certificate_chain: str = None,
        ssl_keystore_key: main_models.UpdateEventStreamingRequestSourceSourceApacheKafkaParametersSslKeystoreKey = None,
        ssl_truststore_certificates: str = None,
        topic: str = None,
        v_switch_ids: str = None,
        value_data_type: str = None,
        vpc_id: str = None,
    ):
        # The endpoint.
        self.bootstraps = bootstraps
        # The consumer group name.
        self.consumer_group = consumer_group
        # The network type of Kafka.
        self.network_type = network_type
        # The consumption offset. Valid values:
        # - latest: The system reads data from the latest offset.
        # - earliest: The system reads data from the earliest offset. This value is supported only for the initial initialization of an unused consumer group.
        self.offset_reset = offset_reset
        # The Kafka SASL authentication mechanism.
        self.sasl_mechanism = sasl_mechanism
        # The password for Kafka SASL authentication.
        self.sasl_password = sasl_password
        # The username for Kafka SASL authentication.
        self.sasl_user = sasl_user
        # The security group ID of the Kafka source.
        self.security_group_id = security_group_id
        # The Kafka security protocol type. Valid values:
        # - SASL_SSL
        # - PLAINTEXT
        # - SASL_PLAINTEXT
        self.security_protocol = security_protocol
        # [Required for encrypted private keys] The Kafka client private key password. This password is required when the client private key is encrypted (that is, the PEM file contains the \"Proc-Type: 4,ENCRYPTED\" or \"ENCRYPTED\" tag). Leave this parameter empty if the private key is not encrypted. Note: This password is used only to decrypt the private key and is unrelated to Kafka authentication.
        self.ssl_key_password = ssl_key_password
        # [Required for mutual authentication] The Kafka client certificate chain. This parameter is required when mutual SSL authentication (ssl.client.auth=required) is enabled on the Kafka server. Format requirements: Base64-encoded PEM format, including the client certificate and the complete certificate chain (client certificate first, followed by intermediate CA certificates, and root CA certificate optional). Note: Ensure that each PEM file content starts with \"-----BEGIN CERTIFICATE-----\" and ends with \"-----END CERTIFICATE-----\", and encode the concatenated content in Base64.
        self.ssl_keystore_certificate_chain = ssl_keystore_certificate_chain
        # [Required for bidirectional authentication] The SSL private key configuration object. When bidirectional SSL authentication is enabled on the Kafka server, the client private key is required. The key supports only the KMS pattern: specify the Key Management Service (KMS) EPS resource that stores the private key by using KmsArn. The system retrieves the private key content from KMS only in memory, which provides higher security. Configuration example: {"KmsArn": "acs:kms:cn-hangzhou:123456789:secret/ssl-key-xxxx", "KmsSecretValueKey": "keystore_private_key"}.
        self.ssl_keystore_key = ssl_keystore_key
        # [Required for SSL] The Kafka server trusted certificate. This certificate is used to authenticate the validity of the Kafka broker SSL certificate and prevent man-in-the-middle attacks. Format requirements: PEM format with Base64 encoding, typically containing the Kafka server CA certificate or the server certificate itself. Example: Perform Base64 encoding on the PEM file content of the CA certificate (ensure it starts with \"-----BEGIN CERTIFICATE-----\" and ends with \"-----END CERTIFICATE-----\"). If Kafka uses a self-signed certificate, you must provide the CA certificate that issued the certificate.
        self.ssl_truststore_certificates = ssl_truststore_certificates
        # The topic name.
        self.topic = topic
        # The vSwitch IDs of the Kafka source.
        self.v_switch_ids = v_switch_ids
        # The data type. Valid values:
        # - Text
        # - Binary
        # - Json
        self.value_data_type = value_data_type
        # The VPC ID of the Kafka source.
        self.vpc_id = vpc_id

    def validate(self):
        if self.ssl_keystore_key:
            self.ssl_keystore_key.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bootstraps is not None:
            result['Bootstraps'] = self.bootstraps

        if self.consumer_group is not None:
            result['ConsumerGroup'] = self.consumer_group

        if self.network_type is not None:
            result['NetworkType'] = self.network_type

        if self.offset_reset is not None:
            result['OffsetReset'] = self.offset_reset

        if self.sasl_mechanism is not None:
            result['SaslMechanism'] = self.sasl_mechanism

        if self.sasl_password is not None:
            result['SaslPassword'] = self.sasl_password

        if self.sasl_user is not None:
            result['SaslUser'] = self.sasl_user

        if self.security_group_id is not None:
            result['SecurityGroupId'] = self.security_group_id

        if self.security_protocol is not None:
            result['SecurityProtocol'] = self.security_protocol

        if self.ssl_key_password is not None:
            result['SslKeyPassword'] = self.ssl_key_password

        if self.ssl_keystore_certificate_chain is not None:
            result['SslKeystoreCertificateChain'] = self.ssl_keystore_certificate_chain

        if self.ssl_keystore_key is not None:
            result['SslKeystoreKey'] = self.ssl_keystore_key.to_map()

        if self.ssl_truststore_certificates is not None:
            result['SslTruststoreCertificates'] = self.ssl_truststore_certificates

        if self.topic is not None:
            result['Topic'] = self.topic

        if self.v_switch_ids is not None:
            result['VSwitchIds'] = self.v_switch_ids

        if self.value_data_type is not None:
            result['ValueDataType'] = self.value_data_type

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Bootstraps') is not None:
            self.bootstraps = m.get('Bootstraps')

        if m.get('ConsumerGroup') is not None:
            self.consumer_group = m.get('ConsumerGroup')

        if m.get('NetworkType') is not None:
            self.network_type = m.get('NetworkType')

        if m.get('OffsetReset') is not None:
            self.offset_reset = m.get('OffsetReset')

        if m.get('SaslMechanism') is not None:
            self.sasl_mechanism = m.get('SaslMechanism')

        if m.get('SaslPassword') is not None:
            self.sasl_password = m.get('SaslPassword')

        if m.get('SaslUser') is not None:
            self.sasl_user = m.get('SaslUser')

        if m.get('SecurityGroupId') is not None:
            self.security_group_id = m.get('SecurityGroupId')

        if m.get('SecurityProtocol') is not None:
            self.security_protocol = m.get('SecurityProtocol')

        if m.get('SslKeyPassword') is not None:
            self.ssl_key_password = m.get('SslKeyPassword')

        if m.get('SslKeystoreCertificateChain') is not None:
            self.ssl_keystore_certificate_chain = m.get('SslKeystoreCertificateChain')

        if m.get('SslKeystoreKey') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSourceSourceApacheKafkaParametersSslKeystoreKey()
            self.ssl_keystore_key = temp_model.from_map(m.get('SslKeystoreKey'))

        if m.get('SslTruststoreCertificates') is not None:
            self.ssl_truststore_certificates = m.get('SslTruststoreCertificates')

        if m.get('Topic') is not None:
            self.topic = m.get('Topic')

        if m.get('VSwitchIds') is not None:
            self.v_switch_ids = m.get('VSwitchIds')

        if m.get('ValueDataType') is not None:
            self.value_data_type = m.get('ValueDataType')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        return self

class UpdateEventStreamingRequestSourceSourceApacheKafkaParametersSslKeystoreKey(DaraModel):
    def __init__(
        self,
        kms_arn: str = None,
        kms_secret_value_key: str = None,
    ):
        # [Required] The ARN of the KMS resource that stores the SSL private key. This ARN is used to locate the KMS instance that stores the client private key. Format example: \"acs:kms:cn-hangzhou:123456789:secret/ssl-keystore-key-xxxx\". How to obtain: View the ARN information of the corresponding key in the KMS console.
        self.kms_arn = kms_arn
        # [KMS KV mode] The key name in the KMS secret. When the secret stored in KMS uses a key-value (KV) structure, specify this parameter to indicate the key corresponding to the SSL private key. Example: If the KMS secret is \"{"ssl_keystore_key":"-----BEGIN PRIVATE KEY-----...","ssl_truststore_key":"..."}\", enter \"ssl_keystore_key\". If the KMS secret uses the plaintext mode (directly storing the PEM content of the private key), leave this parameter empty.
        self.kms_secret_value_key = kms_secret_value_key

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.kms_arn is not None:
            result['KmsArn'] = self.kms_arn

        if self.kms_secret_value_key is not None:
            result['KmsSecretValueKey'] = self.kms_secret_value_key

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('KmsArn') is not None:
            self.kms_arn = m.get('KmsArn')

        if m.get('KmsSecretValueKey') is not None:
            self.kms_secret_value_key = m.get('KmsSecretValueKey')

        return self

class UpdateEventStreamingRequestSink(DaraModel):
    def __init__(
        self,
        sink_agent_core_knowledge_base_parameters: main_models.SinkAgentCoreKnowledgeBaseParameters = None,
        sink_agent_mqknowledge_base_parameters: main_models.SinkAgentMQKnowledgeBaseParameters = None,
        sink_agent_run_parameters: main_models.SinkAgentRunParameters = None,
        sink_apache_kafka_parameters: main_models.UpdateEventStreamingRequestSinkSinkApacheKafkaParameters = None,
        sink_apache_rocket_mqcheckpoint_parameters: main_models.UpdateEventStreamingRequestSinkSinkApacheRocketMQCheckpointParameters = None,
        sink_api_destination_parameters: main_models.SinkApiDestinationParameters = None,
        sink_bai_lian_parameters: main_models.SinkBaiLianParameters = None,
        sink_customized_kafka_connector_parameters: main_models.UpdateEventStreamingRequestSinkSinkCustomizedKafkaConnectorParameters = None,
        sink_customized_kafka_parameters: main_models.UpdateEventStreamingRequestSinkSinkCustomizedKafkaParameters = None,
        sink_dash_vector_parameters: main_models.UpdateEventStreamingRequestSinkSinkDashVectorParameters = None,
        sink_data_hub_parameters: main_models.UpdateEventStreamingRequestSinkSinkDataHubParameters = None,
        sink_data_works_trigger_parameters: main_models.SinkDataWorksTriggerParameters = None,
        sink_doris_parameters: main_models.UpdateEventStreamingRequestSinkSinkDorisParameters = None,
        sink_event_house_parameters: main_models.UpdateEventStreamingRequestSinkSinkEventHouseParameters = None,
        sink_fc_parameters: main_models.UpdateEventStreamingRequestSinkSinkFcParameters = None,
        sink_fnf_parameters: main_models.UpdateEventStreamingRequestSinkSinkFnfParameters = None,
        sink_https_parameters: main_models.SinkHttpsParameters = None,
        sink_kafka_parameters: main_models.UpdateEventStreamingRequestSinkSinkKafkaParameters = None,
        sink_knowledge_base_parameters: main_models.SinkKnowledgeBaseParameters = None,
        sink_lingque_knowledge_base_parameters: main_models.SinkLingqueKnowledgeBaseParameters = None,
        sink_mnsparameters: main_models.UpdateEventStreamingRequestSinkSinkMNSParameters = None,
        sink_mqttparameters: main_models.SinkMQTTParameters = None,
        sink_ossparameters: main_models.SinkOSSParameters = None,
        sink_open_source_rabbit_mqparameters: main_models.UpdateEventStreamingRequestSinkSinkOpenSourceRabbitMQParameters = None,
        sink_prometheus_parameters: main_models.UpdateEventStreamingRequestSinkSinkPrometheusParameters = None,
        sink_rabbit_mqmeta_parameters: main_models.SinkRabbitMQMetaParameters = None,
        sink_rabbit_mqmsg_sync_parameters: main_models.SinkRabbitMQMsgSyncParameters = None,
        sink_rabbit_mqparameters: main_models.UpdateEventStreamingRequestSinkSinkRabbitMQParameters = None,
        sink_rocket_mqcheckpoint_parameters: main_models.UpdateEventStreamingRequestSinkSinkRocketMQCheckpointParameters = None,
        sink_rocket_mqparameters: main_models.UpdateEventStreamingRequestSinkSinkRocketMQParameters = None,
        sink_slsparameters: main_models.UpdateEventStreamingRequestSinkSinkSLSParameters = None,
    ):
        # The parameters for the AgentCore knowledge base.
        self.sink_agent_core_knowledge_base_parameters = sink_agent_core_knowledge_base_parameters
        # The sink parameters for delivering event streams to an AgentMQ knowledge base. When you select this sink, you must provide Catalog, Namespace, KnowledgeBaseName, KnowledgeBaseId, and RoleName.
        self.sink_agent_mqknowledge_base_parameters = sink_agent_mqknowledge_base_parameters
        # The delivery parameters for the agent runtime.
        self.sink_agent_run_parameters = sink_agent_run_parameters
        # The description.
        self.sink_apache_kafka_parameters = sink_apache_kafka_parameters
        # The event source type.
        self.sink_apache_rocket_mqcheckpoint_parameters = sink_apache_rocket_mqcheckpoint_parameters
        # The parameters for the API destination sink.
        self.sink_api_destination_parameters = sink_api_destination_parameters
        # The delivery parameters for Model Studio.
        self.sink_bai_lian_parameters = sink_bai_lian_parameters
        # The Kafka sink connector parameters.
        self.sink_customized_kafka_connector_parameters = sink_customized_kafka_connector_parameters
        # The Kafka sink parameters.
        self.sink_customized_kafka_parameters = sink_customized_kafka_parameters
        # The Sink DashVector parameters.
        self.sink_dash_vector_parameters = sink_dash_vector_parameters
        # The DataHub sink parameters.
        self.sink_data_hub_parameters = sink_data_hub_parameters
        # The delivery parameters for the DataWorks trigger.
        self.sink_data_works_trigger_parameters = sink_data_works_trigger_parameters
        # The event source type.
        self.sink_doris_parameters = sink_doris_parameters
        # The event target name.
        self.sink_event_house_parameters = sink_event_house_parameters
        # The function target.
        self.sink_fc_parameters = sink_fc_parameters
        # The FnF parameters for the sink.
        self.sink_fnf_parameters = sink_fnf_parameters
        # The parameters for the HTTPS sink.
        self.sink_https_parameters = sink_https_parameters
        # The sink Kafka parameters.
        self.sink_kafka_parameters = sink_kafka_parameters
        # The delivery parameters for the knowledge base.
        self.sink_knowledge_base_parameters = sink_knowledge_base_parameters
        # The sink parameters for delivering event streams to a Lingque knowledge base. This parameter is required only when the sink type is Lingque knowledge base.
        self.sink_lingque_knowledge_base_parameters = sink_lingque_knowledge_base_parameters
        # The Simple Message Queue (formerly MNS) event target.
        self.sink_mnsparameters = sink_mnsparameters
        # The delivery parameters for MQTT.
        self.sink_mqttparameters = sink_mqttparameters
        # The delivery parameters for Object Storage Service (OSS).
        self.sink_ossparameters = sink_ossparameters
        # The parameters for the self-managed RabbitMQ sink.
        self.sink_open_source_rabbit_mqparameters = sink_open_source_rabbit_mqparameters
        # The Sink Prometheus parameters.
        self.sink_prometheus_parameters = sink_prometheus_parameters
        # The metadata message delivery parameters for the MSMQ RabbitMQ edition.
        self.sink_rabbit_mqmeta_parameters = sink_rabbit_mqmeta_parameters
        # The message synchronization delivery parameters for the MSMQ RabbitMQ edition.
        self.sink_rabbit_mqmsg_sync_parameters = sink_rabbit_mqmsg_sync_parameters
        # The Sink RabbitMQ parameters.
        self.sink_rabbit_mqparameters = sink_rabbit_mqparameters
        # The event source type.
        self.sink_rocket_mqcheckpoint_parameters = sink_rocket_mqcheckpoint_parameters
        # The parameters for the ApsaraMQ for RocketMQ event target.
        self.sink_rocket_mqparameters = sink_rocket_mqparameters
        # The Simple Log Service (SLS) event target parameters.
        self.sink_slsparameters = sink_slsparameters

    def validate(self):
        if self.sink_agent_core_knowledge_base_parameters:
            self.sink_agent_core_knowledge_base_parameters.validate()
        if self.sink_agent_mqknowledge_base_parameters:
            self.sink_agent_mqknowledge_base_parameters.validate()
        if self.sink_agent_run_parameters:
            self.sink_agent_run_parameters.validate()
        if self.sink_apache_kafka_parameters:
            self.sink_apache_kafka_parameters.validate()
        if self.sink_apache_rocket_mqcheckpoint_parameters:
            self.sink_apache_rocket_mqcheckpoint_parameters.validate()
        if self.sink_api_destination_parameters:
            self.sink_api_destination_parameters.validate()
        if self.sink_bai_lian_parameters:
            self.sink_bai_lian_parameters.validate()
        if self.sink_customized_kafka_connector_parameters:
            self.sink_customized_kafka_connector_parameters.validate()
        if self.sink_customized_kafka_parameters:
            self.sink_customized_kafka_parameters.validate()
        if self.sink_dash_vector_parameters:
            self.sink_dash_vector_parameters.validate()
        if self.sink_data_hub_parameters:
            self.sink_data_hub_parameters.validate()
        if self.sink_data_works_trigger_parameters:
            self.sink_data_works_trigger_parameters.validate()
        if self.sink_doris_parameters:
            self.sink_doris_parameters.validate()
        if self.sink_event_house_parameters:
            self.sink_event_house_parameters.validate()
        if self.sink_fc_parameters:
            self.sink_fc_parameters.validate()
        if self.sink_fnf_parameters:
            self.sink_fnf_parameters.validate()
        if self.sink_https_parameters:
            self.sink_https_parameters.validate()
        if self.sink_kafka_parameters:
            self.sink_kafka_parameters.validate()
        if self.sink_knowledge_base_parameters:
            self.sink_knowledge_base_parameters.validate()
        if self.sink_lingque_knowledge_base_parameters:
            self.sink_lingque_knowledge_base_parameters.validate()
        if self.sink_mnsparameters:
            self.sink_mnsparameters.validate()
        if self.sink_mqttparameters:
            self.sink_mqttparameters.validate()
        if self.sink_ossparameters:
            self.sink_ossparameters.validate()
        if self.sink_open_source_rabbit_mqparameters:
            self.sink_open_source_rabbit_mqparameters.validate()
        if self.sink_prometheus_parameters:
            self.sink_prometheus_parameters.validate()
        if self.sink_rabbit_mqmeta_parameters:
            self.sink_rabbit_mqmeta_parameters.validate()
        if self.sink_rabbit_mqmsg_sync_parameters:
            self.sink_rabbit_mqmsg_sync_parameters.validate()
        if self.sink_rabbit_mqparameters:
            self.sink_rabbit_mqparameters.validate()
        if self.sink_rocket_mqcheckpoint_parameters:
            self.sink_rocket_mqcheckpoint_parameters.validate()
        if self.sink_rocket_mqparameters:
            self.sink_rocket_mqparameters.validate()
        if self.sink_slsparameters:
            self.sink_slsparameters.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.sink_agent_core_knowledge_base_parameters is not None:
            result['SinkAgentCoreKnowledgeBaseParameters'] = self.sink_agent_core_knowledge_base_parameters.to_map()

        if self.sink_agent_mqknowledge_base_parameters is not None:
            result['SinkAgentMQKnowledgeBaseParameters'] = self.sink_agent_mqknowledge_base_parameters.to_map()

        if self.sink_agent_run_parameters is not None:
            result['SinkAgentRunParameters'] = self.sink_agent_run_parameters.to_map()

        if self.sink_apache_kafka_parameters is not None:
            result['SinkApacheKafkaParameters'] = self.sink_apache_kafka_parameters.to_map()

        if self.sink_apache_rocket_mqcheckpoint_parameters is not None:
            result['SinkApacheRocketMQCheckpointParameters'] = self.sink_apache_rocket_mqcheckpoint_parameters.to_map()

        if self.sink_api_destination_parameters is not None:
            result['SinkApiDestinationParameters'] = self.sink_api_destination_parameters.to_map()

        if self.sink_bai_lian_parameters is not None:
            result['SinkBaiLianParameters'] = self.sink_bai_lian_parameters.to_map()

        if self.sink_customized_kafka_connector_parameters is not None:
            result['SinkCustomizedKafkaConnectorParameters'] = self.sink_customized_kafka_connector_parameters.to_map()

        if self.sink_customized_kafka_parameters is not None:
            result['SinkCustomizedKafkaParameters'] = self.sink_customized_kafka_parameters.to_map()

        if self.sink_dash_vector_parameters is not None:
            result['SinkDashVectorParameters'] = self.sink_dash_vector_parameters.to_map()

        if self.sink_data_hub_parameters is not None:
            result['SinkDataHubParameters'] = self.sink_data_hub_parameters.to_map()

        if self.sink_data_works_trigger_parameters is not None:
            result['SinkDataWorksTriggerParameters'] = self.sink_data_works_trigger_parameters.to_map()

        if self.sink_doris_parameters is not None:
            result['SinkDorisParameters'] = self.sink_doris_parameters.to_map()

        if self.sink_event_house_parameters is not None:
            result['SinkEventHouseParameters'] = self.sink_event_house_parameters.to_map()

        if self.sink_fc_parameters is not None:
            result['SinkFcParameters'] = self.sink_fc_parameters.to_map()

        if self.sink_fnf_parameters is not None:
            result['SinkFnfParameters'] = self.sink_fnf_parameters.to_map()

        if self.sink_https_parameters is not None:
            result['SinkHttpsParameters'] = self.sink_https_parameters.to_map()

        if self.sink_kafka_parameters is not None:
            result['SinkKafkaParameters'] = self.sink_kafka_parameters.to_map()

        if self.sink_knowledge_base_parameters is not None:
            result['SinkKnowledgeBaseParameters'] = self.sink_knowledge_base_parameters.to_map()

        if self.sink_lingque_knowledge_base_parameters is not None:
            result['SinkLingqueKnowledgeBaseParameters'] = self.sink_lingque_knowledge_base_parameters.to_map()

        if self.sink_mnsparameters is not None:
            result['SinkMNSParameters'] = self.sink_mnsparameters.to_map()

        if self.sink_mqttparameters is not None:
            result['SinkMQTTParameters'] = self.sink_mqttparameters.to_map()

        if self.sink_ossparameters is not None:
            result['SinkOSSParameters'] = self.sink_ossparameters.to_map()

        if self.sink_open_source_rabbit_mqparameters is not None:
            result['SinkOpenSourceRabbitMQParameters'] = self.sink_open_source_rabbit_mqparameters.to_map()

        if self.sink_prometheus_parameters is not None:
            result['SinkPrometheusParameters'] = self.sink_prometheus_parameters.to_map()

        if self.sink_rabbit_mqmeta_parameters is not None:
            result['SinkRabbitMQMetaParameters'] = self.sink_rabbit_mqmeta_parameters.to_map()

        if self.sink_rabbit_mqmsg_sync_parameters is not None:
            result['SinkRabbitMQMsgSyncParameters'] = self.sink_rabbit_mqmsg_sync_parameters.to_map()

        if self.sink_rabbit_mqparameters is not None:
            result['SinkRabbitMQParameters'] = self.sink_rabbit_mqparameters.to_map()

        if self.sink_rocket_mqcheckpoint_parameters is not None:
            result['SinkRocketMQCheckpointParameters'] = self.sink_rocket_mqcheckpoint_parameters.to_map()

        if self.sink_rocket_mqparameters is not None:
            result['SinkRocketMQParameters'] = self.sink_rocket_mqparameters.to_map()

        if self.sink_slsparameters is not None:
            result['SinkSLSParameters'] = self.sink_slsparameters.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('SinkAgentCoreKnowledgeBaseParameters') is not None:
            temp_model = main_models.SinkAgentCoreKnowledgeBaseParameters()
            self.sink_agent_core_knowledge_base_parameters = temp_model.from_map(m.get('SinkAgentCoreKnowledgeBaseParameters'))

        if m.get('SinkAgentMQKnowledgeBaseParameters') is not None:
            temp_model = main_models.SinkAgentMQKnowledgeBaseParameters()
            self.sink_agent_mqknowledge_base_parameters = temp_model.from_map(m.get('SinkAgentMQKnowledgeBaseParameters'))

        if m.get('SinkAgentRunParameters') is not None:
            temp_model = main_models.SinkAgentRunParameters()
            self.sink_agent_run_parameters = temp_model.from_map(m.get('SinkAgentRunParameters'))

        if m.get('SinkApacheKafkaParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkApacheKafkaParameters()
            self.sink_apache_kafka_parameters = temp_model.from_map(m.get('SinkApacheKafkaParameters'))

        if m.get('SinkApacheRocketMQCheckpointParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkApacheRocketMQCheckpointParameters()
            self.sink_apache_rocket_mqcheckpoint_parameters = temp_model.from_map(m.get('SinkApacheRocketMQCheckpointParameters'))

        if m.get('SinkApiDestinationParameters') is not None:
            temp_model = main_models.SinkApiDestinationParameters()
            self.sink_api_destination_parameters = temp_model.from_map(m.get('SinkApiDestinationParameters'))

        if m.get('SinkBaiLianParameters') is not None:
            temp_model = main_models.SinkBaiLianParameters()
            self.sink_bai_lian_parameters = temp_model.from_map(m.get('SinkBaiLianParameters'))

        if m.get('SinkCustomizedKafkaConnectorParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkCustomizedKafkaConnectorParameters()
            self.sink_customized_kafka_connector_parameters = temp_model.from_map(m.get('SinkCustomizedKafkaConnectorParameters'))

        if m.get('SinkCustomizedKafkaParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkCustomizedKafkaParameters()
            self.sink_customized_kafka_parameters = temp_model.from_map(m.get('SinkCustomizedKafkaParameters'))

        if m.get('SinkDashVectorParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkDashVectorParameters()
            self.sink_dash_vector_parameters = temp_model.from_map(m.get('SinkDashVectorParameters'))

        if m.get('SinkDataHubParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkDataHubParameters()
            self.sink_data_hub_parameters = temp_model.from_map(m.get('SinkDataHubParameters'))

        if m.get('SinkDataWorksTriggerParameters') is not None:
            temp_model = main_models.SinkDataWorksTriggerParameters()
            self.sink_data_works_trigger_parameters = temp_model.from_map(m.get('SinkDataWorksTriggerParameters'))

        if m.get('SinkDorisParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkDorisParameters()
            self.sink_doris_parameters = temp_model.from_map(m.get('SinkDorisParameters'))

        if m.get('SinkEventHouseParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkEventHouseParameters()
            self.sink_event_house_parameters = temp_model.from_map(m.get('SinkEventHouseParameters'))

        if m.get('SinkFcParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkFcParameters()
            self.sink_fc_parameters = temp_model.from_map(m.get('SinkFcParameters'))

        if m.get('SinkFnfParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkFnfParameters()
            self.sink_fnf_parameters = temp_model.from_map(m.get('SinkFnfParameters'))

        if m.get('SinkHttpsParameters') is not None:
            temp_model = main_models.SinkHttpsParameters()
            self.sink_https_parameters = temp_model.from_map(m.get('SinkHttpsParameters'))

        if m.get('SinkKafkaParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkKafkaParameters()
            self.sink_kafka_parameters = temp_model.from_map(m.get('SinkKafkaParameters'))

        if m.get('SinkKnowledgeBaseParameters') is not None:
            temp_model = main_models.SinkKnowledgeBaseParameters()
            self.sink_knowledge_base_parameters = temp_model.from_map(m.get('SinkKnowledgeBaseParameters'))

        if m.get('SinkLingqueKnowledgeBaseParameters') is not None:
            temp_model = main_models.SinkLingqueKnowledgeBaseParameters()
            self.sink_lingque_knowledge_base_parameters = temp_model.from_map(m.get('SinkLingqueKnowledgeBaseParameters'))

        if m.get('SinkMNSParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkMNSParameters()
            self.sink_mnsparameters = temp_model.from_map(m.get('SinkMNSParameters'))

        if m.get('SinkMQTTParameters') is not None:
            temp_model = main_models.SinkMQTTParameters()
            self.sink_mqttparameters = temp_model.from_map(m.get('SinkMQTTParameters'))

        if m.get('SinkOSSParameters') is not None:
            temp_model = main_models.SinkOSSParameters()
            self.sink_ossparameters = temp_model.from_map(m.get('SinkOSSParameters'))

        if m.get('SinkOpenSourceRabbitMQParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkOpenSourceRabbitMQParameters()
            self.sink_open_source_rabbit_mqparameters = temp_model.from_map(m.get('SinkOpenSourceRabbitMQParameters'))

        if m.get('SinkPrometheusParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkPrometheusParameters()
            self.sink_prometheus_parameters = temp_model.from_map(m.get('SinkPrometheusParameters'))

        if m.get('SinkRabbitMQMetaParameters') is not None:
            temp_model = main_models.SinkRabbitMQMetaParameters()
            self.sink_rabbit_mqmeta_parameters = temp_model.from_map(m.get('SinkRabbitMQMetaParameters'))

        if m.get('SinkRabbitMQMsgSyncParameters') is not None:
            temp_model = main_models.SinkRabbitMQMsgSyncParameters()
            self.sink_rabbit_mqmsg_sync_parameters = temp_model.from_map(m.get('SinkRabbitMQMsgSyncParameters'))

        if m.get('SinkRabbitMQParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkRabbitMQParameters()
            self.sink_rabbit_mqparameters = temp_model.from_map(m.get('SinkRabbitMQParameters'))

        if m.get('SinkRocketMQCheckpointParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkRocketMQCheckpointParameters()
            self.sink_rocket_mqcheckpoint_parameters = temp_model.from_map(m.get('SinkRocketMQCheckpointParameters'))

        if m.get('SinkRocketMQParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkRocketMQParameters()
            self.sink_rocket_mqparameters = temp_model.from_map(m.get('SinkRocketMQParameters'))

        if m.get('SinkSLSParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkSLSParameters()
            self.sink_slsparameters = temp_model.from_map(m.get('SinkSLSParameters'))

        return self

class UpdateEventStreamingRequestSinkSinkSLSParameters(DaraModel):
    def __init__(
        self,
        body: main_models.UpdateEventStreamingRequestSinkSinkSLSParametersBody = None,
        content_schema: main_models.UpdateEventStreamingRequestSinkSinkSLSParametersContentSchema = None,
        content_type: main_models.UpdateEventStreamingRequestSinkSinkSLSParametersContentType = None,
        log_store: main_models.UpdateEventStreamingRequestSinkSinkSLSParametersLogStore = None,
        project: main_models.UpdateEventStreamingRequestSinkSinkSLSParametersProject = None,
        role_name: main_models.UpdateEventStreamingRequestSinkSinkSLSParametersRoleName = None,
        topic: main_models.UpdateEventStreamingRequestSinkSinkSLSParametersTopic = None,
    ):
        # The content sent to SLS.
        self.body = body
        # The custom key-value pairs for logs, which take effect only when ContentType is set to KeyValue. Each key-value pair is represented by Key_n and Value_n.
        self.content_schema = content_schema
        # The SLS data format. You can select the default value or configure specified key-value pairs:
        # 
        # - JSON
        # - KeyValue
        self.content_type = content_type
        # The Simple Log Service (SLS) Logstore.
        self.log_store = log_store
        # The Simple Log Service (SLS) project.
        self.project = project
        # When granting authorization for the event bus EventBridge to use this role to read SLS log content, the following conditions must be met: when creating the role for the service in the Resource Access Management (RAM) console, you must select Alibaba Cloud Service, and select event bus for Trusted Service.
        self.role_name = role_name
        # The topic where the log is located, corresponding to the SLS reserved field "topic".
        self.topic = topic

    def validate(self):
        if self.body:
            self.body.validate()
        if self.content_schema:
            self.content_schema.validate()
        if self.content_type:
            self.content_type.validate()
        if self.log_store:
            self.log_store.validate()
        if self.project:
            self.project.validate()
        if self.role_name:
            self.role_name.validate()
        if self.topic:
            self.topic.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body is not None:
            result['Body'] = self.body.to_map()

        if self.content_schema is not None:
            result['ContentSchema'] = self.content_schema.to_map()

        if self.content_type is not None:
            result['ContentType'] = self.content_type.to_map()

        if self.log_store is not None:
            result['LogStore'] = self.log_store.to_map()

        if self.project is not None:
            result['Project'] = self.project.to_map()

        if self.role_name is not None:
            result['RoleName'] = self.role_name.to_map()

        if self.topic is not None:
            result['Topic'] = self.topic.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Body') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkSLSParametersBody()
            self.body = temp_model.from_map(m.get('Body'))

        if m.get('ContentSchema') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkSLSParametersContentSchema()
            self.content_schema = temp_model.from_map(m.get('ContentSchema'))

        if m.get('ContentType') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkSLSParametersContentType()
            self.content_type = temp_model.from_map(m.get('ContentType'))

        if m.get('LogStore') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkSLSParametersLogStore()
            self.log_store = temp_model.from_map(m.get('LogStore'))

        if m.get('Project') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkSLSParametersProject()
            self.project = temp_model.from_map(m.get('Project'))

        if m.get('RoleName') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkSLSParametersRoleName()
            self.role_name = temp_model.from_map(m.get('RoleName'))

        if m.get('Topic') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkSLSParametersTopic()
            self.topic = temp_model.from_map(m.get('Topic'))

        return self

class UpdateEventStreamingRequestSinkSinkSLSParametersTopic(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The topic where the log is located, corresponding to the SLS reserved field "topic".
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkSLSParametersRoleName(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # When granting authorization for the event bus EventBridge to use this role to read SLS log content, the following conditions must be met: when creating the role for the service in the Resource Access Management (RAM) console, you must select Alibaba Cloud Service, and select event bus for Trusted Service.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkSLSParametersProject(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The Simple Log Service (SLS) project.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkSLSParametersLogStore(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The Simple Log Service (SLS) Logstore.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkSLSParametersContentType(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format.
        self.form = form
        # The template style.
        self.template = template
        # The SLS data format.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkSLSParametersContentSchema(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format.
        self.form = form
        # The template style.
        self.template = template
        # The custom key-value pairs.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkSLSParametersBody(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format.
        self.form = form
        # The template style.
        self.template = template
        # The value before transformation.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkRocketMQParameters(DaraModel):
    def __init__(
        self,
        body: main_models.UpdateEventStreamingRequestSinkSinkRocketMQParametersBody = None,
        delivery_order_type: main_models.UpdateEventStreamingRequestSinkSinkRocketMQParametersDeliveryOrderType = None,
        instance_endpoint: main_models.UpdateEventStreamingRequestSinkSinkRocketMQParametersInstanceEndpoint = None,
        instance_id: main_models.UpdateEventStreamingRequestSinkSinkRocketMQParametersInstanceId = None,
        instance_password: main_models.UpdateEventStreamingRequestSinkSinkRocketMQParametersInstancePassword = None,
        instance_type: main_models.UpdateEventStreamingRequestSinkSinkRocketMQParametersInstanceType = None,
        instance_username: main_models.UpdateEventStreamingRequestSinkSinkRocketMQParametersInstanceUsername = None,
        keys: main_models.UpdateEventStreamingRequestSinkSinkRocketMQParametersKeys = None,
        network: main_models.UpdateEventStreamingRequestSinkSinkRocketMQParametersNetwork = None,
        properties: main_models.UpdateEventStreamingRequestSinkSinkRocketMQParametersProperties = None,
        security_group_id: main_models.UpdateEventStreamingRequestSinkSinkRocketMQParametersSecurityGroupId = None,
        sharding_key: main_models.UpdateEventStreamingRequestSinkSinkRocketMQParametersShardingKey = None,
        tags: main_models.UpdateEventStreamingRequestSinkSinkRocketMQParametersTags = None,
        topic: main_models.UpdateEventStreamingRequestSinkSinkRocketMQParametersTopic = None,
        v_switch_ids: main_models.UpdateEventStreamingRequestSinkSinkRocketMQParametersVSwitchIds = None,
        vpc_id: main_models.UpdateEventStreamingRequestSinkSinkRocketMQParametersVpcId = None,
    ):
        # The message content.
        self.body = body
        # The delivery order type of messages. This parameter is optional. Default value: Concurrent delivery.
        self.delivery_order_type = delivery_order_type
        # The endpoint of the instance.
        self.instance_endpoint = instance_endpoint
        # The target service type is ApsaraMQ for RocketMQ.
        self.instance_id = instance_id
        # The password of the instance.
        self.instance_password = instance_password
        # The instance type.
        self.instance_type = instance_type
        # The username of the instance.
        self.instance_username = instance_username
        # The filter properties.
        self.keys = keys
        # The network type. Valid values:
        # 
        # - PublicNetwork
        # - PrivateNetwork
        self.network = network
        # The filter properties.
        self.properties = properties
        # The security group ID.
        self.security_group_id = security_group_id
        # The sharding key of the message.
        # > When DeliveryOrderType is set to Orderly, this parameter specifies the event content transformation rule for the ShardingKey attribute when writing messages downstream. When the source is RocketMQ, ShardingKey can be left empty. In this case, the message ShardingKey is generated by concatenating the upstream BrokerName and QueueId.
        self.sharding_key = sharding_key
        # The filter properties.
        self.tags = tags
        # The topic of the ApsaraMQ for RocketMQ instance.
        self.topic = topic
        # The vSwitch ID.
        self.v_switch_ids = v_switch_ids
        # The ID of the VPC.
        self.vpc_id = vpc_id

    def validate(self):
        if self.body:
            self.body.validate()
        if self.delivery_order_type:
            self.delivery_order_type.validate()
        if self.instance_endpoint:
            self.instance_endpoint.validate()
        if self.instance_id:
            self.instance_id.validate()
        if self.instance_password:
            self.instance_password.validate()
        if self.instance_type:
            self.instance_type.validate()
        if self.instance_username:
            self.instance_username.validate()
        if self.keys:
            self.keys.validate()
        if self.network:
            self.network.validate()
        if self.properties:
            self.properties.validate()
        if self.security_group_id:
            self.security_group_id.validate()
        if self.sharding_key:
            self.sharding_key.validate()
        if self.tags:
            self.tags.validate()
        if self.topic:
            self.topic.validate()
        if self.v_switch_ids:
            self.v_switch_ids.validate()
        if self.vpc_id:
            self.vpc_id.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body is not None:
            result['Body'] = self.body.to_map()

        if self.delivery_order_type is not None:
            result['DeliveryOrderType'] = self.delivery_order_type.to_map()

        if self.instance_endpoint is not None:
            result['InstanceEndpoint'] = self.instance_endpoint.to_map()

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id.to_map()

        if self.instance_password is not None:
            result['InstancePassword'] = self.instance_password.to_map()

        if self.instance_type is not None:
            result['InstanceType'] = self.instance_type.to_map()

        if self.instance_username is not None:
            result['InstanceUsername'] = self.instance_username.to_map()

        if self.keys is not None:
            result['Keys'] = self.keys.to_map()

        if self.network is not None:
            result['Network'] = self.network.to_map()

        if self.properties is not None:
            result['Properties'] = self.properties.to_map()

        if self.security_group_id is not None:
            result['SecurityGroupId'] = self.security_group_id.to_map()

        if self.sharding_key is not None:
            result['ShardingKey'] = self.sharding_key.to_map()

        if self.tags is not None:
            result['Tags'] = self.tags.to_map()

        if self.topic is not None:
            result['Topic'] = self.topic.to_map()

        if self.v_switch_ids is not None:
            result['VSwitchIds'] = self.v_switch_ids.to_map()

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Body') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkRocketMQParametersBody()
            self.body = temp_model.from_map(m.get('Body'))

        if m.get('DeliveryOrderType') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkRocketMQParametersDeliveryOrderType()
            self.delivery_order_type = temp_model.from_map(m.get('DeliveryOrderType'))

        if m.get('InstanceEndpoint') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkRocketMQParametersInstanceEndpoint()
            self.instance_endpoint = temp_model.from_map(m.get('InstanceEndpoint'))

        if m.get('InstanceId') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkRocketMQParametersInstanceId()
            self.instance_id = temp_model.from_map(m.get('InstanceId'))

        if m.get('InstancePassword') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkRocketMQParametersInstancePassword()
            self.instance_password = temp_model.from_map(m.get('InstancePassword'))

        if m.get('InstanceType') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkRocketMQParametersInstanceType()
            self.instance_type = temp_model.from_map(m.get('InstanceType'))

        if m.get('InstanceUsername') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkRocketMQParametersInstanceUsername()
            self.instance_username = temp_model.from_map(m.get('InstanceUsername'))

        if m.get('Keys') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkRocketMQParametersKeys()
            self.keys = temp_model.from_map(m.get('Keys'))

        if m.get('Network') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkRocketMQParametersNetwork()
            self.network = temp_model.from_map(m.get('Network'))

        if m.get('Properties') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkRocketMQParametersProperties()
            self.properties = temp_model.from_map(m.get('Properties'))

        if m.get('SecurityGroupId') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkRocketMQParametersSecurityGroupId()
            self.security_group_id = temp_model.from_map(m.get('SecurityGroupId'))

        if m.get('ShardingKey') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkRocketMQParametersShardingKey()
            self.sharding_key = temp_model.from_map(m.get('ShardingKey'))

        if m.get('Tags') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkRocketMQParametersTags()
            self.tags = temp_model.from_map(m.get('Tags'))

        if m.get('Topic') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkRocketMQParametersTopic()
            self.topic = temp_model.from_map(m.get('Topic'))

        if m.get('VSwitchIds') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkRocketMQParametersVSwitchIds()
            self.v_switch_ids = temp_model.from_map(m.get('VSwitchIds'))

        if m.get('VpcId') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkRocketMQParametersVpcId()
            self.vpc_id = temp_model.from_map(m.get('VpcId'))

        return self

class UpdateEventStreamingRequestSinkSinkRocketMQParametersVpcId(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The event transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The ID of the VPC.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkRocketMQParametersVSwitchIds(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The vSwitch ID.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkRocketMQParametersTopic(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The topic of the ApsaraMQ for RocketMQ instance.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkRocketMQParametersTags(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format.
        self.form = form
        # The template style.
        self.template = template
        # The value before transformation.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkRocketMQParametersShardingKey(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The sharding key value.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkRocketMQParametersSecurityGroupId(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The security group ID.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkRocketMQParametersProperties(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format.
        self.form = form
        # The template style.
        self.template = template
        # The value before transformation.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkRocketMQParametersNetwork(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The network type. Valid values:
        # 
        # - PublicNetwork
        # - PrivateNetwork
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkRocketMQParametersKeys(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format.
        self.form = form
        # The template style.
        self.template = template
        # The value before transformation.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkRocketMQParametersInstanceUsername(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The username of the instance.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkRocketMQParametersInstanceType(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The instance type. Valid values:
        # 
        # - Cloud_4: ApsaraMQ for RocketMQ 4.0 instance (default)
        # - Cloud_5: ApsaraMQ for RocketMQ 5.0 instance
        # - SelfBuilt: Self-managed Apache RocketMQ cluster
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkRocketMQParametersInstancePassword(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The password of the instance.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkRocketMQParametersInstanceId(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The instance ID of the ApsaraMQ for RocketMQ instance.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkRocketMQParametersInstanceEndpoint(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The endpoint of the instance.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkRocketMQParametersDeliveryOrderType(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The delivery order type. Valid values:
        # - **Orderly:** Orderly delivery.
        # - **Concurrently:** Concurrent delivery.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkRocketMQParametersBody(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format.
        self.form = form
        # The template style.
        self.template = template
        # The value before transformation.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkRocketMQCheckpointParameters(DaraModel):
    def __init__(
        self,
        consume_timestamp: main_models.UpdateEventStreamingRequestSinkSinkRocketMQCheckpointParametersConsumeTimestamp = None,
        group: main_models.UpdateEventStreamingRequestSinkSinkRocketMQCheckpointParametersGroup = None,
        instance_id: str = None,
        instance_type: str = None,
        topic: main_models.UpdateEventStreamingRequestSinkSinkRocketMQCheckpointParametersTopic = None,
    ):
        # The timestamp when the message is consumed.
        self.consume_timestamp = consume_timestamp
        # The group ID of the consumer group.
        self.group = group
        # The instance ID.
        self.instance_id = instance_id
        # The instance type. Valid values:
        # 
        # - Cloud_4: Alibaba Cloud Message Queue for Apache RocketMQ 4.0 instance.
        # - Cloud_5: Alibaba Cloud Message Queue for Apache RocketMQ 5.0 instance.
        self.instance_type = instance_type
        # The topic of the Message Queue for Apache RocketMQ instance.
        self.topic = topic

    def validate(self):
        if self.consume_timestamp:
            self.consume_timestamp.validate()
        if self.group:
            self.group.validate()
        if self.topic:
            self.topic.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.consume_timestamp is not None:
            result['ConsumeTimestamp'] = self.consume_timestamp.to_map()

        if self.group is not None:
            result['Group'] = self.group.to_map()

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.instance_type is not None:
            result['InstanceType'] = self.instance_type

        if self.topic is not None:
            result['Topic'] = self.topic.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConsumeTimestamp') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkRocketMQCheckpointParametersConsumeTimestamp()
            self.consume_timestamp = temp_model.from_map(m.get('ConsumeTimestamp'))

        if m.get('Group') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkRocketMQCheckpointParametersGroup()
            self.group = temp_model.from_map(m.get('Group'))

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('InstanceType') is not None:
            self.instance_type = m.get('InstanceType')

        if m.get('Topic') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkRocketMQCheckpointParametersTopic()
            self.topic = temp_model.from_map(m.get('Topic'))

        return self

class UpdateEventStreamingRequestSinkSinkRocketMQCheckpointParametersTopic(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The name of the topic in the Message Queue for Apache RocketMQ instance.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkRocketMQCheckpointParametersGroup(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The consumer group.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkRocketMQCheckpointParametersConsumeTimestamp(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The timestamp.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkRabbitMQParameters(DaraModel):
    def __init__(
        self,
        body: main_models.UpdateEventStreamingRequestSinkSinkRabbitMQParametersBody = None,
        exchange: main_models.UpdateEventStreamingRequestSinkSinkRabbitMQParametersExchange = None,
        instance_id: main_models.UpdateEventStreamingRequestSinkSinkRabbitMQParametersInstanceId = None,
        message_id: main_models.UpdateEventStreamingRequestSinkSinkRabbitMQParametersMessageId = None,
        network_type: main_models.UpdateEventStreamingRequestSinkSinkRabbitMQParametersNetworkType = None,
        properties: main_models.UpdateEventStreamingRequestSinkSinkRabbitMQParametersProperties = None,
        queue_name: main_models.UpdateEventStreamingRequestSinkSinkRabbitMQParametersQueueName = None,
        routing_key: main_models.UpdateEventStreamingRequestSinkSinkRabbitMQParametersRoutingKey = None,
        security_group_id: main_models.UpdateEventStreamingRequestSinkSinkRabbitMQParametersSecurityGroupId = None,
        target_type: main_models.UpdateEventStreamingRequestSinkSinkRabbitMQParametersTargetType = None,
        v_switch_ids: main_models.UpdateEventStreamingRequestSinkSinkRabbitMQParametersVSwitchIds = None,
        virtual_host_name: main_models.UpdateEventStreamingRequestSinkSinkRabbitMQParametersVirtualHostName = None,
        vpc_id: main_models.UpdateEventStreamingRequestSinkSinkRabbitMQParametersVpcId = None,
    ):
        # The message content.
        self.body = body
        # The Exchange mode. This parameter is required only when the TargetType parameter is set to Exchange.
        self.exchange = exchange
        # The target service type is MSMQ for RabbitMQ.
        self.instance_id = instance_id
        # The message ID.
        self.message_id = message_id
        # The network type configuration used to connect to the target ApsaraMQ for RabbitMQ instance. When PrivateNetwork is used, VpcId, VSwitchIds, and SecurityGroupId must be configured at the same time. When updating an event stream, if you want to retain the original private network configuration, you must specify these network parameters at the same time.
        self.network_type = network_type
        # The filter properties.
        self.properties = properties
        # The Queue mode. This parameter is required only when the TargetType parameter is set to Queue.
        self.queue_name = queue_name
        # The routing rule of the message. This parameter is required only when the TargetType parameter is set to Exchange.
        self.routing_key = routing_key
        # The security group configuration used to connect to the target ApsaraMQ for RabbitMQ instance. This parameter is required when NetworkType.Value is set to PrivateNetwork.
        self.security_group_id = security_group_id
        # The target type.
        self.target_type = target_type
        # The vSwitch configuration used to connect to the target ApsaraMQ for RabbitMQ instance. This parameter is required when NetworkType.Value is set to PrivateNetwork.
        self.v_switch_ids = v_switch_ids
        # The name of the vhost for the MSMQ for RabbitMQ instance.
        self.virtual_host_name = virtual_host_name
        # The VPC configuration of the target ApsaraMQ for RabbitMQ instance. This parameter is required when NetworkType.Value is set to PrivateNetwork.
        self.vpc_id = vpc_id

    def validate(self):
        if self.body:
            self.body.validate()
        if self.exchange:
            self.exchange.validate()
        if self.instance_id:
            self.instance_id.validate()
        if self.message_id:
            self.message_id.validate()
        if self.network_type:
            self.network_type.validate()
        if self.properties:
            self.properties.validate()
        if self.queue_name:
            self.queue_name.validate()
        if self.routing_key:
            self.routing_key.validate()
        if self.security_group_id:
            self.security_group_id.validate()
        if self.target_type:
            self.target_type.validate()
        if self.v_switch_ids:
            self.v_switch_ids.validate()
        if self.virtual_host_name:
            self.virtual_host_name.validate()
        if self.vpc_id:
            self.vpc_id.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body is not None:
            result['Body'] = self.body.to_map()

        if self.exchange is not None:
            result['Exchange'] = self.exchange.to_map()

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id.to_map()

        if self.message_id is not None:
            result['MessageId'] = self.message_id.to_map()

        if self.network_type is not None:
            result['NetworkType'] = self.network_type.to_map()

        if self.properties is not None:
            result['Properties'] = self.properties.to_map()

        if self.queue_name is not None:
            result['QueueName'] = self.queue_name.to_map()

        if self.routing_key is not None:
            result['RoutingKey'] = self.routing_key.to_map()

        if self.security_group_id is not None:
            result['SecurityGroupId'] = self.security_group_id.to_map()

        if self.target_type is not None:
            result['TargetType'] = self.target_type.to_map()

        if self.v_switch_ids is not None:
            result['VSwitchIds'] = self.v_switch_ids.to_map()

        if self.virtual_host_name is not None:
            result['VirtualHostName'] = self.virtual_host_name.to_map()

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Body') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkRabbitMQParametersBody()
            self.body = temp_model.from_map(m.get('Body'))

        if m.get('Exchange') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkRabbitMQParametersExchange()
            self.exchange = temp_model.from_map(m.get('Exchange'))

        if m.get('InstanceId') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkRabbitMQParametersInstanceId()
            self.instance_id = temp_model.from_map(m.get('InstanceId'))

        if m.get('MessageId') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkRabbitMQParametersMessageId()
            self.message_id = temp_model.from_map(m.get('MessageId'))

        if m.get('NetworkType') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkRabbitMQParametersNetworkType()
            self.network_type = temp_model.from_map(m.get('NetworkType'))

        if m.get('Properties') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkRabbitMQParametersProperties()
            self.properties = temp_model.from_map(m.get('Properties'))

        if m.get('QueueName') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkRabbitMQParametersQueueName()
            self.queue_name = temp_model.from_map(m.get('QueueName'))

        if m.get('RoutingKey') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkRabbitMQParametersRoutingKey()
            self.routing_key = temp_model.from_map(m.get('RoutingKey'))

        if m.get('SecurityGroupId') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkRabbitMQParametersSecurityGroupId()
            self.security_group_id = temp_model.from_map(m.get('SecurityGroupId'))

        if m.get('TargetType') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkRabbitMQParametersTargetType()
            self.target_type = temp_model.from_map(m.get('TargetType'))

        if m.get('VSwitchIds') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkRabbitMQParametersVSwitchIds()
            self.v_switch_ids = temp_model.from_map(m.get('VSwitchIds'))

        if m.get('VirtualHostName') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkRabbitMQParametersVirtualHostName()
            self.virtual_host_name = temp_model.from_map(m.get('VirtualHostName'))

        if m.get('VpcId') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkRabbitMQParametersVpcId()
            self.vpc_id = temp_model.from_map(m.get('VpcId'))

        return self

class UpdateEventStreamingRequestSinkSinkRabbitMQParametersVpcId(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The parameter assignment method. Set this parameter to CONSTANT to use a fixed value.
        self.form = form
        # The template content. This network parameter uses a fixed value configuration and does not perform template conversion. You do not need to specify this field.
        self.template = template
        # The VPC ID of the target ApsaraMQ for RabbitMQ instance.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkRabbitMQParametersVirtualHostName(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The name of the vhost for the MSMQ for RabbitMQ instance.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkRabbitMQParametersVSwitchIds(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The parameter assignment method. Set this parameter to CONSTANT to use a fixed value.
        self.form = form
        # The template content. This network parameter uses a fixed value configuration and does not perform template conversion. You do not need to specify this field.
        self.template = template
        # The vSwitch IDs used to connect to the target ApsaraMQ for RabbitMQ instance. Separate multiple vSwitch IDs with commas (,).
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkRabbitMQParametersTargetType(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The target type. Valid values:
        # - Exchange: Exchange mode.
        # - Queue: Queue mode.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkRabbitMQParametersSecurityGroupId(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The parameter assignment method. Set this parameter to CONSTANT to use a fixed value.
        self.form = form
        # The template content. This network parameter uses a fixed value configuration and does not perform template conversion. You do not need to specify this field.
        self.template = template
        # The security group ID used to connect to the target ApsaraMQ for RabbitMQ instance.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkRabbitMQParametersRoutingKey(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The routing rule of the message.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkRabbitMQParametersQueueName(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The name of the queue for the instance.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkRabbitMQParametersProperties(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format.
        self.form = form
        # The template style.
        self.template = template
        # The value before transformation.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkRabbitMQParametersNetworkType(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The parameter assignment method. Set this parameter to CONSTANT to use a fixed value.
        self.form = form
        # The template content. This network parameter uses a fixed value configuration and does not perform template conversion. You do not need to specify this field.
        self.template = template
        # The network type used to connect to the target ApsaraMQ for RabbitMQ instance. Valid values: PublicNetwork, which indicates the Internet. PrivateNetwork, which indicates a VPC.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkRabbitMQParametersMessageId(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format.
        self.form = form
        # The template style.
        self.template = template
        # The value before transformation.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkRabbitMQParametersInstanceId(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The instance ID of the MSMQ for RabbitMQ instance.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkRabbitMQParametersExchange(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The name of the exchange for the MSMQ for RabbitMQ instance.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkRabbitMQParametersBody(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format.
        self.form = form
        # The template style.
        self.template = template
        # The value before transformation.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkPrometheusParameters(DaraModel):
    def __init__(
        self,
        authorization_type: main_models.UpdateEventStreamingRequestSinkSinkPrometheusParametersAuthorizationType = None,
        data: main_models.UpdateEventStreamingRequestSinkSinkPrometheusParametersData = None,
        header_parameters: main_models.UpdateEventStreamingRequestSinkSinkPrometheusParametersHeaderParameters = None,
        network_type: main_models.UpdateEventStreamingRequestSinkSinkPrometheusParametersNetworkType = None,
        password: main_models.UpdateEventStreamingRequestSinkSinkPrometheusParametersPassword = None,
        security_group_id: main_models.UpdateEventStreamingRequestSinkSinkPrometheusParametersSecurityGroupId = None,
        tls_ca_cert_id: main_models.UpdateEventStreamingRequestSinkSinkPrometheusParametersTlsCaCertId = None,
        tls_client_cert_id: main_models.UpdateEventStreamingRequestSinkSinkPrometheusParametersTlsClientCertId = None,
        tls_enabled: main_models.UpdateEventStreamingRequestSinkSinkPrometheusParametersTlsEnabled = None,
        tls_protocols: main_models.UpdateEventStreamingRequestSinkSinkPrometheusParametersTlsProtocols = None,
        tls_role_name: main_models.UpdateEventStreamingRequestSinkSinkPrometheusParametersTlsRoleName = None,
        tls_verify_hostname: main_models.UpdateEventStreamingRequestSinkSinkPrometheusParametersTlsVerifyHostname = None,
        url: main_models.UpdateEventStreamingRequestSinkSinkPrometheusParametersURL = None,
        username: main_models.UpdateEventStreamingRequestSinkSinkPrometheusParametersUsername = None,
        v_switch_id: main_models.UpdateEventStreamingRequestSinkSinkPrometheusParametersVSwitchId = None,
        vpc_id: main_models.UpdateEventStreamingRequestSinkSinkPrometheusParametersVpcId = None,
    ):
        # The authentication method.
        self.authorization_type = authorization_type
        # The metric content.
        self.data = data
        # The data structure of the request header parameters.
        self.header_parameters = header_parameters
        # The network type.
        self.network_type = network_type
        # The password.
        self.password = password
        # The security group ID.
        self.security_group_id = security_group_id
        # [Required when TLS is enabled] The ID of the trusted CA certificate, which is the ID of the CA certificate uploaded in Certificate Management Service (CAS). This ID is used to verify the validity of the Prometheus server certificate and prevent man-in-the-middle attacks.
        self.tls_ca_cert_id = tls_ca_cert_id
        # [Required for two-way authentication] The ID of the client certificate, which is the ID of the client certificate uploaded in CAS. After you configure this parameter, two-way (mTLS) authentication is enabled, and the Prometheus server verifies the client identity.
        self.tls_client_cert_id = tls_client_cert_id
        # Specifies whether to enable custom TLS configuration. Valid values: true (enable) and false (disable). After you enable this feature, you can configure one-way or two-way (mTLS) authentication by using TlsCaCertId and TlsClientCertId.
        self.tls_enabled = tls_enabled
        # The allowed TLS TLS versions. Separate multiple versions with commas (,). If this parameter is not specified, the default TLS version of the server is used.
        self.tls_protocols = tls_protocols
        # The name of the Resource Access Management (RAM) role that authorizes EventBridge to read certificate content in Certificate Management Service (CAS). You must create a role in the RAM console and set the trusted service to EventBridge.
        self.tls_role_name = tls_role_name
        # Specifies whether to verify the hostname in the server certificate. Valid values: true (verify) and false (do not verify). Default value: true.
        self.tls_verify_hostname = tls_verify_hostname
        # The Prometheus Remote Write URL.
        self.url = url
        # The username.
        self.username = username
        # The vSwitch ID.
        self.v_switch_id = v_switch_id
        # The ID of the VPC.
        self.vpc_id = vpc_id

    def validate(self):
        if self.authorization_type:
            self.authorization_type.validate()
        if self.data:
            self.data.validate()
        if self.header_parameters:
            self.header_parameters.validate()
        if self.network_type:
            self.network_type.validate()
        if self.password:
            self.password.validate()
        if self.security_group_id:
            self.security_group_id.validate()
        if self.tls_ca_cert_id:
            self.tls_ca_cert_id.validate()
        if self.tls_client_cert_id:
            self.tls_client_cert_id.validate()
        if self.tls_enabled:
            self.tls_enabled.validate()
        if self.tls_protocols:
            self.tls_protocols.validate()
        if self.tls_role_name:
            self.tls_role_name.validate()
        if self.tls_verify_hostname:
            self.tls_verify_hostname.validate()
        if self.url:
            self.url.validate()
        if self.username:
            self.username.validate()
        if self.v_switch_id:
            self.v_switch_id.validate()
        if self.vpc_id:
            self.vpc_id.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.authorization_type is not None:
            result['AuthorizationType'] = self.authorization_type.to_map()

        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.header_parameters is not None:
            result['HeaderParameters'] = self.header_parameters.to_map()

        if self.network_type is not None:
            result['NetworkType'] = self.network_type.to_map()

        if self.password is not None:
            result['Password'] = self.password.to_map()

        if self.security_group_id is not None:
            result['SecurityGroupId'] = self.security_group_id.to_map()

        if self.tls_ca_cert_id is not None:
            result['TlsCaCertId'] = self.tls_ca_cert_id.to_map()

        if self.tls_client_cert_id is not None:
            result['TlsClientCertId'] = self.tls_client_cert_id.to_map()

        if self.tls_enabled is not None:
            result['TlsEnabled'] = self.tls_enabled.to_map()

        if self.tls_protocols is not None:
            result['TlsProtocols'] = self.tls_protocols.to_map()

        if self.tls_role_name is not None:
            result['TlsRoleName'] = self.tls_role_name.to_map()

        if self.tls_verify_hostname is not None:
            result['TlsVerifyHostname'] = self.tls_verify_hostname.to_map()

        if self.url is not None:
            result['URL'] = self.url.to_map()

        if self.username is not None:
            result['Username'] = self.username.to_map()

        if self.v_switch_id is not None:
            result['VSwitchId'] = self.v_switch_id.to_map()

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuthorizationType') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkPrometheusParametersAuthorizationType()
            self.authorization_type = temp_model.from_map(m.get('AuthorizationType'))

        if m.get('Data') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkPrometheusParametersData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('HeaderParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkPrometheusParametersHeaderParameters()
            self.header_parameters = temp_model.from_map(m.get('HeaderParameters'))

        if m.get('NetworkType') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkPrometheusParametersNetworkType()
            self.network_type = temp_model.from_map(m.get('NetworkType'))

        if m.get('Password') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkPrometheusParametersPassword()
            self.password = temp_model.from_map(m.get('Password'))

        if m.get('SecurityGroupId') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkPrometheusParametersSecurityGroupId()
            self.security_group_id = temp_model.from_map(m.get('SecurityGroupId'))

        if m.get('TlsCaCertId') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkPrometheusParametersTlsCaCertId()
            self.tls_ca_cert_id = temp_model.from_map(m.get('TlsCaCertId'))

        if m.get('TlsClientCertId') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkPrometheusParametersTlsClientCertId()
            self.tls_client_cert_id = temp_model.from_map(m.get('TlsClientCertId'))

        if m.get('TlsEnabled') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkPrometheusParametersTlsEnabled()
            self.tls_enabled = temp_model.from_map(m.get('TlsEnabled'))

        if m.get('TlsProtocols') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkPrometheusParametersTlsProtocols()
            self.tls_protocols = temp_model.from_map(m.get('TlsProtocols'))

        if m.get('TlsRoleName') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkPrometheusParametersTlsRoleName()
            self.tls_role_name = temp_model.from_map(m.get('TlsRoleName'))

        if m.get('TlsVerifyHostname') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkPrometheusParametersTlsVerifyHostname()
            self.tls_verify_hostname = temp_model.from_map(m.get('TlsVerifyHostname'))

        if m.get('URL') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkPrometheusParametersURL()
            self.url = temp_model.from_map(m.get('URL'))

        if m.get('Username') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkPrometheusParametersUsername()
            self.username = temp_model.from_map(m.get('Username'))

        if m.get('VSwitchId') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkPrometheusParametersVSwitchId()
            self.v_switch_id = temp_model.from_map(m.get('VSwitchId'))

        if m.get('VpcId') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkPrometheusParametersVpcId()
            self.vpc_id = temp_model.from_map(m.get('VpcId'))

        return self

class UpdateEventStreamingRequestSinkSinkPrometheusParametersVpcId(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The ID of the VPC.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkPrometheusParametersVSwitchId(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The vSwitch ID.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkPrometheusParametersUsername(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The username.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkPrometheusParametersURL(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The Prometheus Remote Write URL.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkPrometheusParametersTlsVerifyHostname(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The method used to generate the parameter value. Valid values: CONSTANT (constant), JSONPATH (extracted from the event content), and TEMPLATE (template). Default value: CONSTANT.
        self.form = form
        # The template content. Specify this parameter when Form is set to TEMPLATE.
        self.template = template
        # The parameter value. Specify whether to verify the hostname in the server certificate. Valid values: true and false.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkPrometheusParametersTlsRoleName(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The method used to generate the parameter value. Valid values: CONSTANT (constant), JSONPATH (extracted from the event content), and TEMPLATE (template). Default value: CONSTANT.
        self.form = form
        # The template content. Specify this parameter when Form is set to TEMPLATE.
        self.template = template
        # The parameter value. Enter the name of the RAM role.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkPrometheusParametersTlsProtocols(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The method used to generate the parameter value. Valid values: CONSTANT (constant), JSONPATH (extracted from the event content), and TEMPLATE (template). Default value: CONSTANT.
        self.form = form
        # The template content. Specify this parameter when Form is set to TEMPLATE.
        self.template = template
        # The parameter value. Enter the allowed TLS protocol versions and separate multiple versions with commas (,).
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkPrometheusParametersTlsEnabled(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The method used to generate the parameter value. Valid values: CONSTANT (constant), JSONPATH (extracted from the event content), and TEMPLATE (template). Default value: CONSTANT.
        self.form = form
        # The template content. Specify this parameter when Form is set to TEMPLATE.
        self.template = template
        # The parameter value. Specify whether to enable TLS. Valid values: true and false.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkPrometheusParametersTlsClientCertId(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The method used to generate the parameter value. Valid values: CONSTANT (constant), JSONPATH (extracted from the event content), and TEMPLATE (template). Default value: CONSTANT.
        self.form = form
        # The template content. Specify this parameter when Form is set to TEMPLATE.
        self.template = template
        # The parameter value. Enter the ID of the client certificate in Certificate Management Service (CAS).
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkPrometheusParametersTlsCaCertId(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The method used to generate the parameter value. Valid values: CONSTANT (constant), JSONPATH (extracted from the event content), and TEMPLATE (template). Default value: CONSTANT.
        self.form = form
        # The template content. Specify this parameter when Form is set to TEMPLATE.
        self.template = template
        # The parameter value. Specify the ID of the CA certificate in CAS.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkPrometheusParametersSecurityGroupId(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The security group ID.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkPrometheusParametersPassword(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The password.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkPrometheusParametersNetworkType(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The network type. Valid values:
        # - PublicNetwork
        # - PrivateNetwork
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkPrometheusParametersHeaderParameters(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Valid values:
        # - JSONPATH: JSONPath.
        # - CONSTANT: constant.
        # - TEMPLATE: template.
        self.form = form
        # The HTTP request header template style. Specify this parameter when Form is set to TEMPLATE. The transformed event content must be in JSON format.
        self.template = template
        # - If Form is set to CONSTANT: the constant value.
        # - If Form is set to JSONPATH: the content extracted by using JSONPath.
        # - If Form is set to TEMPLATE: the template variable.
        # 
        # Note: The Value field cannot exceed 10,240 characters.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkPrometheusParametersData(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: JSONPATH.
        self.form = form
        # The template style.
        self.template = template
        # The metric content.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkPrometheusParametersAuthorizationType(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The authentication method.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkOpenSourceRabbitMQParameters(DaraModel):
    def __init__(
        self,
        auth_type: str = None,
        body: main_models.UpdateEventStreamingRequestSinkSinkOpenSourceRabbitMQParametersBody = None,
        endpoint: str = None,
        exchange: str = None,
        message_id: main_models.UpdateEventStreamingRequestSinkSinkOpenSourceRabbitMQParametersMessageId = None,
        network_type: str = None,
        password: str = None,
        properties: main_models.UpdateEventStreamingRequestSinkSinkOpenSourceRabbitMQParametersProperties = None,
        queue_name: str = None,
        routing_key: main_models.UpdateEventStreamingRequestSinkSinkOpenSourceRabbitMQParametersRoutingKey = None,
        security_group_id: str = None,
        target_type: str = None,
        username: str = None,
        v_switch_ids: str = None,
        virtual_host_name: str = None,
        vpc_id: str = None,
    ):
        # The authentication type. Valid values:
        # 
        # - ACL
        # - No configuration required
        self.auth_type = auth_type
        # The content of the message body.
        self.body = body
        # The endpoint.
        self.endpoint = endpoint
        # The name of the exchange in RabbitMQ. This parameter takes effect only when TargetType is set to Exchange.
        self.exchange = exchange
        # The unique identifier of the message.
        self.message_id = message_id
        # The network type. Valid values:
        # 
        # - PrivateNetwork
        # - PublicNetwork
        self.network_type = network_type
        # The password used to access the RabbitMQ instance.
        self.password = password
        # The additional properties of the message.
        self.properties = properties
        # The name of the queue in RabbitMQ. This parameter takes effect only when TargetType is set to Queue.
        self.queue_name = queue_name
        # The routing key of the message.
        self.routing_key = routing_key
        # The security group ID.
        self.security_group_id = security_group_id
        # The target type for message delivery.
        # 
        # - **Exchange**: Routes messages through an exchange.
        # 
        # - **Queue**: Delivers messages directly to a specified queue.
        self.target_type = target_type
        # The username used to access the RabbitMQ instance.
        self.username = username
        # The vSwitch ID.
        self.v_switch_ids = v_switch_ids
        # The name of the RabbitMQ virtual host.
        self.virtual_host_name = virtual_host_name
        # The VPC ID.
        self.vpc_id = vpc_id

    def validate(self):
        if self.body:
            self.body.validate()
        if self.message_id:
            self.message_id.validate()
        if self.properties:
            self.properties.validate()
        if self.routing_key:
            self.routing_key.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auth_type is not None:
            result['AuthType'] = self.auth_type

        if self.body is not None:
            result['Body'] = self.body.to_map()

        if self.endpoint is not None:
            result['Endpoint'] = self.endpoint

        if self.exchange is not None:
            result['Exchange'] = self.exchange

        if self.message_id is not None:
            result['MessageId'] = self.message_id.to_map()

        if self.network_type is not None:
            result['NetworkType'] = self.network_type

        if self.password is not None:
            result['Password'] = self.password

        if self.properties is not None:
            result['Properties'] = self.properties.to_map()

        if self.queue_name is not None:
            result['QueueName'] = self.queue_name

        if self.routing_key is not None:
            result['RoutingKey'] = self.routing_key.to_map()

        if self.security_group_id is not None:
            result['SecurityGroupId'] = self.security_group_id

        if self.target_type is not None:
            result['TargetType'] = self.target_type

        if self.username is not None:
            result['Username'] = self.username

        if self.v_switch_ids is not None:
            result['VSwitchIds'] = self.v_switch_ids

        if self.virtual_host_name is not None:
            result['VirtualHostName'] = self.virtual_host_name

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuthType') is not None:
            self.auth_type = m.get('AuthType')

        if m.get('Body') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkOpenSourceRabbitMQParametersBody()
            self.body = temp_model.from_map(m.get('Body'))

        if m.get('Endpoint') is not None:
            self.endpoint = m.get('Endpoint')

        if m.get('Exchange') is not None:
            self.exchange = m.get('Exchange')

        if m.get('MessageId') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkOpenSourceRabbitMQParametersMessageId()
            self.message_id = temp_model.from_map(m.get('MessageId'))

        if m.get('NetworkType') is not None:
            self.network_type = m.get('NetworkType')

        if m.get('Password') is not None:
            self.password = m.get('Password')

        if m.get('Properties') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkOpenSourceRabbitMQParametersProperties()
            self.properties = temp_model.from_map(m.get('Properties'))

        if m.get('QueueName') is not None:
            self.queue_name = m.get('QueueName')

        if m.get('RoutingKey') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkOpenSourceRabbitMQParametersRoutingKey()
            self.routing_key = temp_model.from_map(m.get('RoutingKey'))

        if m.get('SecurityGroupId') is not None:
            self.security_group_id = m.get('SecurityGroupId')

        if m.get('TargetType') is not None:
            self.target_type = m.get('TargetType')

        if m.get('Username') is not None:
            self.username = m.get('Username')

        if m.get('VSwitchIds') is not None:
            self.v_switch_ids = m.get('VSwitchIds')

        if m.get('VirtualHostName') is not None:
            self.virtual_host_name = m.get('VirtualHostName')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        return self

class UpdateEventStreamingRequestSinkSinkOpenSourceRabbitMQParametersRoutingKey(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The value of the routing key.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkOpenSourceRabbitMQParametersProperties(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The property content.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkOpenSourceRabbitMQParametersMessageId(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The value of the message ID.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkOpenSourceRabbitMQParametersBody(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The raw data value.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkMNSParameters(DaraModel):
    def __init__(
        self,
        body: main_models.UpdateEventStreamingRequestSinkSinkMNSParametersBody = None,
        is_base_64encode: main_models.UpdateEventStreamingRequestSinkSinkMNSParametersIsBase64Encode = None,
        queue_name: main_models.UpdateEventStreamingRequestSinkSinkMNSParametersQueueName = None,
    ):
        # The message content.
        self.body = body
        # Specifies whether to enable Base64 encoding.
        self.is_base_64encode = is_base_64encode
        # The target service type, which is Simple Message Queue (formerly MNS).
        self.queue_name = queue_name

    def validate(self):
        if self.body:
            self.body.validate()
        if self.is_base_64encode:
            self.is_base_64encode.validate()
        if self.queue_name:
            self.queue_name.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body is not None:
            result['Body'] = self.body.to_map()

        if self.is_base_64encode is not None:
            result['IsBase64Encode'] = self.is_base_64encode.to_map()

        if self.queue_name is not None:
            result['QueueName'] = self.queue_name.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Body') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkMNSParametersBody()
            self.body = temp_model.from_map(m.get('Body'))

        if m.get('IsBase64Encode') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkMNSParametersIsBase64Encode()
            self.is_base_64encode = temp_model.from_map(m.get('IsBase64Encode'))

        if m.get('QueueName') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkMNSParametersQueueName()
            self.queue_name = temp_model.from_map(m.get('QueueName'))

        return self

class UpdateEventStreamingRequestSinkSinkMNSParametersQueueName(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The name of the Simple Message Queue (formerly MNS) queue.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkMNSParametersIsBase64Encode(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The event transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # Enables Base64 encoding.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkMNSParametersBody(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format.
        self.form = form
        # The template style.
        self.template = template
        # The value before transformation.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkKafkaParameters(DaraModel):
    def __init__(
        self,
        acks: main_models.UpdateEventStreamingRequestSinkSinkKafkaParametersAcks = None,
        compression_type: str = None,
        dynamic_topic: main_models.UpdateEventStreamingRequestSinkSinkKafkaParametersDynamicTopic = None,
        headers: main_models.UpdateEventStreamingRequestSinkSinkKafkaParametersHeaders = None,
        instance_id: main_models.UpdateEventStreamingRequestSinkSinkKafkaParametersInstanceId = None,
        key: main_models.UpdateEventStreamingRequestSinkSinkKafkaParametersKey = None,
        topic: main_models.UpdateEventStreamingRequestSinkSinkKafkaParametersTopic = None,
        value: main_models.UpdateEventStreamingRequestSinkSinkKafkaParametersValue = None,
    ):
        # The Kafka write acknowledgment mode. Valid values:
        # - acks=0: No response from the server is required. This mode provides high performance but has a high risk of data loss.
        # - acks=1: A response is returned after the primary node successfully writes the data. This mode provides medium performance and has a medium risk of data loss. Data may be lost if the primary node goes down.
        # - acks=all: A response is returned after the primary node successfully writes the data and the secondary nodes successfully synchronize the data. This mode provides low performance but high data security. Data is lost only if both the primary and secondary nodes go down.
        self.acks = acks
        # The compression type.
        self.compression_type = compression_type
        # Specifies the target topic routing policy for messages. If both the Topic and DynamicTopic parameters are specified, the value of the DynamicTopic parameter takes precedence. The following two configuration modes are supported:
        #     1. **Static constant mode**: Enter a fixed topic name string (for example, "order_created"). All messages are sent to this topic.
        #     2. **Dynamic extraction mode**: Enter a standard JSONPath expression (for example, "$.user.id" or "$.metadata.category"). The system parses the upstream message body and extracts the value of the matched field as the target topic name.
        self.dynamic_topic = dynamic_topic
        # The additional metadata of the Kafka message.
        self.headers = headers
        # The target service type is MSMQ for Apache Kafka.
        self.instance_id = instance_id
        # The identifier of the message.
        self.key = key
        # The topic name.
        self.topic = topic
        # The content of the message body.
        self.value = value

    def validate(self):
        if self.acks:
            self.acks.validate()
        if self.dynamic_topic:
            self.dynamic_topic.validate()
        if self.headers:
            self.headers.validate()
        if self.instance_id:
            self.instance_id.validate()
        if self.key:
            self.key.validate()
        if self.topic:
            self.topic.validate()
        if self.value:
            self.value.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.acks is not None:
            result['Acks'] = self.acks.to_map()

        if self.compression_type is not None:
            result['CompressionType'] = self.compression_type

        if self.dynamic_topic is not None:
            result['DynamicTopic'] = self.dynamic_topic.to_map()

        if self.headers is not None:
            result['Headers'] = self.headers.to_map()

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id.to_map()

        if self.key is not None:
            result['Key'] = self.key.to_map()

        if self.topic is not None:
            result['Topic'] = self.topic.to_map()

        if self.value is not None:
            result['Value'] = self.value.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Acks') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkKafkaParametersAcks()
            self.acks = temp_model.from_map(m.get('Acks'))

        if m.get('CompressionType') is not None:
            self.compression_type = m.get('CompressionType')

        if m.get('DynamicTopic') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkKafkaParametersDynamicTopic()
            self.dynamic_topic = temp_model.from_map(m.get('DynamicTopic'))

        if m.get('Headers') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkKafkaParametersHeaders()
            self.headers = temp_model.from_map(m.get('Headers'))

        if m.get('InstanceId') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkKafkaParametersInstanceId()
            self.instance_id = temp_model.from_map(m.get('InstanceId'))

        if m.get('Key') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkKafkaParametersKey()
            self.key = temp_model.from_map(m.get('Key'))

        if m.get('Topic') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkKafkaParametersTopic()
            self.topic = temp_model.from_map(m.get('Topic'))

        if m.get('Value') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkKafkaParametersValue()
            self.value = temp_model.from_map(m.get('Value'))

        return self

class UpdateEventStreamingRequestSinkSinkKafkaParametersValue(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format.
        self.form = form
        # The template style.
        self.template = template
        # The value before transformation.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkKafkaParametersTopic(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The topic name.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkKafkaParametersKey(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The identifier of the message.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkKafkaParametersInstanceId(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The instance ID.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkKafkaParametersHeaders(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Valid values:
        # 
        # - ORIGINAL: Complete event.
        # - JSONPATH: Partial event.
        # - CONSTANT: Constant.
        # - TEMPLATE: Template.
        self.form = form
        # The template style.
        self.template = template
        # The value before transformation.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkKafkaParametersDynamicTopic(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation type. Valid values:
        # - CONSTANT: a fixed value.
        # - JSONPATH: extracted from the upstream based on the path.
        self.form = form
        # The template.
        self.template = template
        # The value.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkKafkaParametersAcks(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The Kafka write acknowledgment mode. Valid values:
        # - acks=0: No response from the server is required. This mode provides high performance but has a high risk of data loss.
        # - acks=1: A response is returned after the primary node successfully writes the data. This mode provides medium performance and has a medium risk of data loss. Data may be lost if the primary node goes down.
        # - acks=all: A response is returned after the primary node successfully writes the data and the secondary nodes successfully synchronize the data. This mode provides low performance but high data security. Data is lost only if both the primary and secondary nodes go down.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkFnfParameters(DaraModel):
    def __init__(
        self,
        execution_name: main_models.UpdateEventStreamingRequestSinkSinkFnfParametersExecutionName = None,
        flow_name: main_models.UpdateEventStreamingRequestSinkSinkFnfParametersFlowName = None,
        input: main_models.UpdateEventStreamingRequestSinkSinkFnfParametersInput = None,
        role_name: main_models.UpdateEventStreamingRequestSinkSinkFnfParametersRoleName = None,
    ):
        # The name of the execution.
        self.execution_name = execution_name
        # The name of the flow.
        self.flow_name = flow_name
        # The input for the execution.
        self.input = input
        # The role configuration.
        self.role_name = role_name

    def validate(self):
        if self.execution_name:
            self.execution_name.validate()
        if self.flow_name:
            self.flow_name.validate()
        if self.input:
            self.input.validate()
        if self.role_name:
            self.role_name.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.execution_name is not None:
            result['ExecutionName'] = self.execution_name.to_map()

        if self.flow_name is not None:
            result['FlowName'] = self.flow_name.to_map()

        if self.input is not None:
            result['Input'] = self.input.to_map()

        if self.role_name is not None:
            result['RoleName'] = self.role_name.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ExecutionName') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkFnfParametersExecutionName()
            self.execution_name = temp_model.from_map(m.get('ExecutionName'))

        if m.get('FlowName') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkFnfParametersFlowName()
            self.flow_name = temp_model.from_map(m.get('FlowName'))

        if m.get('Input') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkFnfParametersInput()
            self.input = temp_model.from_map(m.get('Input'))

        if m.get('RoleName') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkFnfParametersRoleName()
            self.role_name = temp_model.from_map(m.get('RoleName'))

        return self

class UpdateEventStreamingRequestSinkSinkFnfParametersRoleName(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The role configuration.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkFnfParametersInput(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The input for the execution.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkFnfParametersFlowName(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The name of the flow.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkFnfParametersExecutionName(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The name of the execution.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkFcParameters(DaraModel):
    def __init__(
        self,
        body: main_models.UpdateEventStreamingRequestSinkSinkFcParametersBody = None,
        concurrency: main_models.UpdateEventStreamingRequestSinkSinkFcParametersConcurrency = None,
        data_format: main_models.UpdateEventStreamingRequestSinkSinkFcParametersDataFormat = None,
        function_name: main_models.UpdateEventStreamingRequestSinkSinkFcParametersFunctionName = None,
        invocation_type: main_models.UpdateEventStreamingRequestSinkSinkFcParametersInvocationType = None,
        qualifier: main_models.UpdateEventStreamingRequestSinkSinkFcParametersQualifier = None,
        service_name: main_models.UpdateEventStreamingRequestSinkSinkFcParametersServiceName = None,
    ):
        # The request body sent to the function.
        self.body = body
        # The delivery concurrency. Minimum value: 1.
        self.concurrency = concurrency
        # The format transformation rule for the event content.
        self.data_format = data_format
        # The name of the function.
        self.function_name = function_name
        # The invocation type. Valid values:
        # - Sync: Synchronous.
        # - Async: Asynchronous.
        self.invocation_type = invocation_type
        # The alias of the service to which the function belongs.
        self.qualifier = qualifier
        # The name of the service.
        self.service_name = service_name

    def validate(self):
        if self.body:
            self.body.validate()
        if self.concurrency:
            self.concurrency.validate()
        if self.data_format:
            self.data_format.validate()
        if self.function_name:
            self.function_name.validate()
        if self.invocation_type:
            self.invocation_type.validate()
        if self.qualifier:
            self.qualifier.validate()
        if self.service_name:
            self.service_name.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body is not None:
            result['Body'] = self.body.to_map()

        if self.concurrency is not None:
            result['Concurrency'] = self.concurrency.to_map()

        if self.data_format is not None:
            result['DataFormat'] = self.data_format.to_map()

        if self.function_name is not None:
            result['FunctionName'] = self.function_name.to_map()

        if self.invocation_type is not None:
            result['InvocationType'] = self.invocation_type.to_map()

        if self.qualifier is not None:
            result['Qualifier'] = self.qualifier.to_map()

        if self.service_name is not None:
            result['ServiceName'] = self.service_name.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Body') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkFcParametersBody()
            self.body = temp_model.from_map(m.get('Body'))

        if m.get('Concurrency') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkFcParametersConcurrency()
            self.concurrency = temp_model.from_map(m.get('Concurrency'))

        if m.get('DataFormat') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkFcParametersDataFormat()
            self.data_format = temp_model.from_map(m.get('DataFormat'))

        if m.get('FunctionName') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkFcParametersFunctionName()
            self.function_name = temp_model.from_map(m.get('FunctionName'))

        if m.get('InvocationType') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkFcParametersInvocationType()
            self.invocation_type = temp_model.from_map(m.get('InvocationType'))

        if m.get('Qualifier') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkFcParametersQualifier()
            self.qualifier = temp_model.from_map(m.get('Qualifier'))

        if m.get('ServiceName') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkFcParametersServiceName()
            self.service_name = temp_model.from_map(m.get('ServiceName'))

        return self

class UpdateEventStreamingRequestSinkSinkFcParametersServiceName(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The name of the service.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkFcParametersQualifier(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The alias of the service to which the function belongs.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkFcParametersInvocationType(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The invocation type.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkFcParametersFunctionName(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The name of the function.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkFcParametersDataFormat(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Valid values:
        # 
        # - ORIGINAL: Complete event.
        # - JSONPATH: Partial event.
        # - CONSTANT: Constant.
        # - TEMPLATE: Template.
        self.form = form
        # The template style.
        self.template = template
        # The value before transformation.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkFcParametersConcurrency(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The delivery concurrency. Minimum value: 1.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkFcParametersBody(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format.
        self.form = form
        # The template style.
        self.template = template
        # The value before transformation.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkEventHouseParameters(DaraModel):
    def __init__(
        self,
        catalog_name: str = None,
        event_table_name: str = None,
        mapping_rules: List[main_models.UpdateEventStreamingRequestSinkSinkEventHouseParametersMappingRules] = None,
        namespace_name: str = None,
    ):
        # The catalog name.
        self.catalog_name = catalog_name
        # The name of the target table.
        self.event_table_name = event_table_name
        # The field mapping rules.
        self.mapping_rules = mapping_rules
        # The namespace of the target table.
        self.namespace_name = namespace_name

    def validate(self):
        if self.mapping_rules:
            for v1 in self.mapping_rules:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.catalog_name is not None:
            result['CatalogName'] = self.catalog_name

        if self.event_table_name is not None:
            result['EventTableName'] = self.event_table_name

        result['MappingRules'] = []
        if self.mapping_rules is not None:
            for k1 in self.mapping_rules:
                result['MappingRules'].append(k1.to_map() if k1 else None)

        if self.namespace_name is not None:
            result['NamespaceName'] = self.namespace_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CatalogName') is not None:
            self.catalog_name = m.get('CatalogName')

        if m.get('EventTableName') is not None:
            self.event_table_name = m.get('EventTableName')

        self.mapping_rules = []
        if m.get('MappingRules') is not None:
            for k1 in m.get('MappingRules'):
                temp_model = main_models.UpdateEventStreamingRequestSinkSinkEventHouseParametersMappingRules()
                self.mapping_rules.append(temp_model.from_map(k1))

        if m.get('NamespaceName') is not None:
            self.namespace_name = m.get('NamespaceName')

        return self

class UpdateEventStreamingRequestSinkSinkEventHouseParametersMappingRules(DaraModel):
    def __init__(
        self,
        column_name: str = None,
        column_type: str = None,
        column_value: main_models.UpdateEventStreamingRequestSinkSinkEventHouseParametersMappingRulesColumnValue = None,
    ):
        # The column name.
        self.column_name = column_name
        # The column type.
        self.column_type = column_type
        # The extraction rule for column values.
        self.column_value = column_value

    def validate(self):
        if self.column_value:
            self.column_value.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.column_name is not None:
            result['ColumnName'] = self.column_name

        if self.column_type is not None:
            result['ColumnType'] = self.column_type

        if self.column_value is not None:
            result['ColumnValue'] = self.column_value.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ColumnName') is not None:
            self.column_name = m.get('ColumnName')

        if m.get('ColumnType') is not None:
            self.column_type = m.get('ColumnType')

        if m.get('ColumnValue') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkEventHouseParametersMappingRulesColumnValue()
            self.column_value = temp_model.from_map(m.get('ColumnValue'))

        return self

class UpdateEventStreamingRequestSinkSinkEventHouseParametersMappingRulesColumnValue(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation method, such as JSONPATH.
        self.form = form
        # The template configuration.
        self.template = template
        # The extraction path, such as $.data.value.name.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkDorisParameters(DaraModel):
    def __init__(
        self,
        be_http_endpoint: main_models.UpdateEventStreamingRequestSinkSinkDorisParametersBeHttpEndpoint = None,
        body: main_models.UpdateEventStreamingRequestSinkSinkDorisParametersBody = None,
        database: main_models.UpdateEventStreamingRequestSinkSinkDorisParametersDatabase = None,
        fe_http_endpoint: main_models.UpdateEventStreamingRequestSinkSinkDorisParametersFeHttpEndpoint = None,
        network_type: main_models.UpdateEventStreamingRequestSinkSinkDorisParametersNetworkType = None,
        password: main_models.UpdateEventStreamingRequestSinkSinkDorisParametersPassword = None,
        query_endpoint: main_models.UpdateEventStreamingRequestSinkSinkDorisParametersQueryEndpoint = None,
        security_group_id: main_models.UpdateEventStreamingRequestSinkSinkDorisParametersSecurityGroupId = None,
        table: main_models.UpdateEventStreamingRequestSinkSinkDorisParametersTable = None,
        user_name: main_models.UpdateEventStreamingRequestSinkSinkDorisParametersUserName = None,
        v_switch_ids: main_models.UpdateEventStreamingRequestSinkSinkDorisParametersVSwitchIds = None,
        vpc_id: main_models.UpdateEventStreamingRequestSinkSinkDorisParametersVpcId = None,
    ):
        # The BE public HTTP protocol endpoint.
        self.be_http_endpoint = be_http_endpoint
        # The message content.
        self.body = body
        # The database.
        self.database = database
        # The FE HTTP protocol endpoint.
        self.fe_http_endpoint = fe_http_endpoint
        # The network.
        self.network_type = network_type
        # The password.
        self.password = password
        # The MySQL protocol endpoint.
        self.query_endpoint = query_endpoint
        # The security group.
        self.security_group_id = security_group_id
        # The destination table.
        self.table = table
        # The username.
        self.user_name = user_name
        # The vSwitch.
        self.v_switch_ids = v_switch_ids
        # The ID of the VPC.
        self.vpc_id = vpc_id

    def validate(self):
        if self.be_http_endpoint:
            self.be_http_endpoint.validate()
        if self.body:
            self.body.validate()
        if self.database:
            self.database.validate()
        if self.fe_http_endpoint:
            self.fe_http_endpoint.validate()
        if self.network_type:
            self.network_type.validate()
        if self.password:
            self.password.validate()
        if self.query_endpoint:
            self.query_endpoint.validate()
        if self.security_group_id:
            self.security_group_id.validate()
        if self.table:
            self.table.validate()
        if self.user_name:
            self.user_name.validate()
        if self.v_switch_ids:
            self.v_switch_ids.validate()
        if self.vpc_id:
            self.vpc_id.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.be_http_endpoint is not None:
            result['BeHttpEndpoint'] = self.be_http_endpoint.to_map()

        if self.body is not None:
            result['Body'] = self.body.to_map()

        if self.database is not None:
            result['Database'] = self.database.to_map()

        if self.fe_http_endpoint is not None:
            result['FeHttpEndpoint'] = self.fe_http_endpoint.to_map()

        if self.network_type is not None:
            result['NetworkType'] = self.network_type.to_map()

        if self.password is not None:
            result['Password'] = self.password.to_map()

        if self.query_endpoint is not None:
            result['QueryEndpoint'] = self.query_endpoint.to_map()

        if self.security_group_id is not None:
            result['SecurityGroupId'] = self.security_group_id.to_map()

        if self.table is not None:
            result['Table'] = self.table.to_map()

        if self.user_name is not None:
            result['UserName'] = self.user_name.to_map()

        if self.v_switch_ids is not None:
            result['VSwitchIds'] = self.v_switch_ids.to_map()

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BeHttpEndpoint') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkDorisParametersBeHttpEndpoint()
            self.be_http_endpoint = temp_model.from_map(m.get('BeHttpEndpoint'))

        if m.get('Body') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkDorisParametersBody()
            self.body = temp_model.from_map(m.get('Body'))

        if m.get('Database') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkDorisParametersDatabase()
            self.database = temp_model.from_map(m.get('Database'))

        if m.get('FeHttpEndpoint') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkDorisParametersFeHttpEndpoint()
            self.fe_http_endpoint = temp_model.from_map(m.get('FeHttpEndpoint'))

        if m.get('NetworkType') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkDorisParametersNetworkType()
            self.network_type = temp_model.from_map(m.get('NetworkType'))

        if m.get('Password') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkDorisParametersPassword()
            self.password = temp_model.from_map(m.get('Password'))

        if m.get('QueryEndpoint') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkDorisParametersQueryEndpoint()
            self.query_endpoint = temp_model.from_map(m.get('QueryEndpoint'))

        if m.get('SecurityGroupId') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkDorisParametersSecurityGroupId()
            self.security_group_id = temp_model.from_map(m.get('SecurityGroupId'))

        if m.get('Table') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkDorisParametersTable()
            self.table = temp_model.from_map(m.get('Table'))

        if m.get('UserName') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkDorisParametersUserName()
            self.user_name = temp_model.from_map(m.get('UserName'))

        if m.get('VSwitchIds') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkDorisParametersVSwitchIds()
            self.v_switch_ids = temp_model.from_map(m.get('VSwitchIds'))

        if m.get('VpcId') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkDorisParametersVpcId()
            self.vpc_id = temp_model.from_map(m.get('VpcId'))

        return self

class UpdateEventStreamingRequestSinkSinkDorisParametersVpcId(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The ID of the VPC.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkDorisParametersVSwitchIds(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The vSwitch.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkDorisParametersUserName(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The username.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkDorisParametersTable(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The destination table.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkDorisParametersSecurityGroupId(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The security group.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkDorisParametersQueryEndpoint(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The MySQL protocol endpoint.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkDorisParametersPassword(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The password.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkDorisParametersNetworkType(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The network.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkDorisParametersFeHttpEndpoint(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The FE HTTP protocol endpoint.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkDorisParametersDatabase(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The database.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkDorisParametersBody(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The message content.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkDorisParametersBeHttpEndpoint(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The BE public HTTP protocol endpoint.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkDataHubParameters(DaraModel):
    def __init__(
        self,
        body: main_models.UpdateEventStreamingRequestSinkSinkDataHubParametersBody = None,
        content_schema: main_models.UpdateEventStreamingRequestSinkSinkDataHubParametersContentSchema = None,
        content_type: main_models.UpdateEventStreamingRequestSinkSinkDataHubParametersContentType = None,
        project: main_models.UpdateEventStreamingRequestSinkSinkDataHubParametersProject = None,
        role_name: main_models.UpdateEventStreamingRequestSinkSinkDataHubParametersRoleName = None,
        topic: main_models.UpdateEventStreamingRequestSinkSinkDataHubParametersTopic = None,
        topic_schema: main_models.UpdateEventStreamingRequestSinkSinkDataHubParametersTopicSchema = None,
        topic_type: main_models.UpdateEventStreamingRequestSinkSinkDataHubParametersTopicType = None,
    ):
        # The record content template for the BLOB type.
        self.body = body
        # The key-value pairs of custom logs. This parameter takes effect only when ContentType is set to KeyValue. Each key-value pair is represented by Key_n and Value_n.
        self.content_schema = content_schema
        # The data format. You can use the default format or configure specific key-value pairs. Valid values:
        # 
        # - JSON
        # - KeyValue
        self.content_type = content_type
        # The name of the DataHub project.
        self.project = project
        # The name of the task role.
        self.role_name = role_name
        # The name of the DataHub topic.
        self.topic = topic
        # The topic content schema for the TUPLE type.
        self.topic_schema = topic_schema
        # The topic type. Valid values:
        # 
        # - TUPLE
        # - BLOB
        self.topic_type = topic_type

    def validate(self):
        if self.body:
            self.body.validate()
        if self.content_schema:
            self.content_schema.validate()
        if self.content_type:
            self.content_type.validate()
        if self.project:
            self.project.validate()
        if self.role_name:
            self.role_name.validate()
        if self.topic:
            self.topic.validate()
        if self.topic_schema:
            self.topic_schema.validate()
        if self.topic_type:
            self.topic_type.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body is not None:
            result['Body'] = self.body.to_map()

        if self.content_schema is not None:
            result['ContentSchema'] = self.content_schema.to_map()

        if self.content_type is not None:
            result['ContentType'] = self.content_type.to_map()

        if self.project is not None:
            result['Project'] = self.project.to_map()

        if self.role_name is not None:
            result['RoleName'] = self.role_name.to_map()

        if self.topic is not None:
            result['Topic'] = self.topic.to_map()

        if self.topic_schema is not None:
            result['TopicSchema'] = self.topic_schema.to_map()

        if self.topic_type is not None:
            result['TopicType'] = self.topic_type.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Body') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkDataHubParametersBody()
            self.body = temp_model.from_map(m.get('Body'))

        if m.get('ContentSchema') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkDataHubParametersContentSchema()
            self.content_schema = temp_model.from_map(m.get('ContentSchema'))

        if m.get('ContentType') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkDataHubParametersContentType()
            self.content_type = temp_model.from_map(m.get('ContentType'))

        if m.get('Project') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkDataHubParametersProject()
            self.project = temp_model.from_map(m.get('Project'))

        if m.get('RoleName') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkDataHubParametersRoleName()
            self.role_name = temp_model.from_map(m.get('RoleName'))

        if m.get('Topic') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkDataHubParametersTopic()
            self.topic = temp_model.from_map(m.get('Topic'))

        if m.get('TopicSchema') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkDataHubParametersTopicSchema()
            self.topic_schema = temp_model.from_map(m.get('TopicSchema'))

        if m.get('TopicType') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkDataHubParametersTopicType()
            self.topic_type = temp_model.from_map(m.get('TopicType'))

        return self

class UpdateEventStreamingRequestSinkSinkDataHubParametersTopicType(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The topic type. Valid values:
        # 
        # - TUPLE
        # - BLOB
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkDataHubParametersTopicSchema(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format.
        self.form = form
        # The template style.
        self.template = template
        # The topic content schema for the TUPLE type.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkDataHubParametersTopic(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The name of the DataHub topic.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkDataHubParametersRoleName(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The name of the task role.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkDataHubParametersProject(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The name of the DataHub project.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkDataHubParametersContentType(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format.
        self.form = form
        # The template style.
        self.template = template
        # The value before transformation.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkDataHubParametersContentSchema(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The template style.
        self.form = form
        # The template style.
        self.template = template
        # The value before transformation.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkDataHubParametersBody(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format.
        self.form = form
        # The template style.
        self.template = template
        # The record content template for the BLOB type.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkDashVectorParameters(DaraModel):
    def __init__(
        self,
        api_key: str = None,
        collection: str = None,
        dash_vector_schema_parameters: List[main_models.UpdateEventStreamingRequestSinkSinkDashVectorParametersDashVectorSchemaParameters] = None,
        instance_id: str = None,
        network: str = None,
        operation: str = None,
        partition: main_models.UpdateEventStreamingRequestSinkSinkDashVectorParametersPartition = None,
        primary_key_id: main_models.UpdateEventStreamingRequestSinkSinkDashVectorParametersPrimaryKeyId = None,
        vector: main_models.UpdateEventStreamingRequestSinkSinkDashVectorParametersVector = None,
    ):
        # The API key created in the DashVector console.
        self.api_key = api_key
        # The name of the collection.
        self.collection = collection
        # The schema field definitions for the table entries when inserting data into DashVector. The transformed event content must be in JSON format.
        self.dash_vector_schema_parameters = dash_vector_schema_parameters
        # The instance ID.
        self.instance_id = instance_id
        # The network type. Valid values:
        # - PrivateNetwork
        # - PublicNetwork
        self.network = network
        # The DashVector database operation type. Valid values:
        # - Delete
        # - Upsert
        self.operation = operation
        # The partition. Default value: default.
        self.partition = partition
        # The primary key ID used when inserting or deleting a record. If you do not specify this field, a random primary key ID is used.
        self.primary_key_id = primary_key_id
        # The vector to be inserted into the DashVector record.
        self.vector = vector

    def validate(self):
        if self.dash_vector_schema_parameters:
            for v1 in self.dash_vector_schema_parameters:
                 if v1:
                    v1.validate()
        if self.partition:
            self.partition.validate()
        if self.primary_key_id:
            self.primary_key_id.validate()
        if self.vector:
            self.vector.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.api_key is not None:
            result['ApiKey'] = self.api_key

        if self.collection is not None:
            result['Collection'] = self.collection

        result['DashVectorSchemaParameters'] = []
        if self.dash_vector_schema_parameters is not None:
            for k1 in self.dash_vector_schema_parameters:
                result['DashVectorSchemaParameters'].append(k1.to_map() if k1 else None)

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.network is not None:
            result['Network'] = self.network

        if self.operation is not None:
            result['Operation'] = self.operation

        if self.partition is not None:
            result['Partition'] = self.partition.to_map()

        if self.primary_key_id is not None:
            result['PrimaryKeyId'] = self.primary_key_id.to_map()

        if self.vector is not None:
            result['Vector'] = self.vector.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApiKey') is not None:
            self.api_key = m.get('ApiKey')

        if m.get('Collection') is not None:
            self.collection = m.get('Collection')

        self.dash_vector_schema_parameters = []
        if m.get('DashVectorSchemaParameters') is not None:
            for k1 in m.get('DashVectorSchemaParameters'):
                temp_model = main_models.UpdateEventStreamingRequestSinkSinkDashVectorParametersDashVectorSchemaParameters()
                self.dash_vector_schema_parameters.append(temp_model.from_map(k1))

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('Network') is not None:
            self.network = m.get('Network')

        if m.get('Operation') is not None:
            self.operation = m.get('Operation')

        if m.get('Partition') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkDashVectorParametersPartition()
            self.partition = temp_model.from_map(m.get('Partition'))

        if m.get('PrimaryKeyId') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkDashVectorParametersPrimaryKeyId()
            self.primary_key_id = temp_model.from_map(m.get('PrimaryKeyId'))

        if m.get('Vector') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkDashVectorParametersVector()
            self.vector = temp_model.from_map(m.get('Vector'))

        return self

class UpdateEventStreamingRequestSinkSinkDashVectorParametersVector(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format.
        self.form = form
        # The template style.
        self.template = template
        # The content extracted by using JSONPath. The Value field cannot exceed 10,240 characters.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkDashVectorParametersPrimaryKeyId(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Valid values:
        # - JSONPATH
        # - TEMPLATE
        self.form = form
        # The primary key ID template. This field is required only when Form is set to TEMPLATE.
        self.template = template
        # If Form is set to JSONPATH, this parameter specifies the content extracted by using JSONPath. If Form is set to TEMPLATE, this parameter specifies the template variable. The Value field cannot exceed 10,240 characters.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkDashVectorParametersPartition(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Valid values:
        # - JSONPATH
        # - CONSTANT
        self.form = form
        # The template style.
        self.template = template
        # If Form is set to CONSTANT, this parameter specifies a constant value. If Form is set to JSONPATH, this parameter specifies the content extracted by using JSONPath. The Value field cannot exceed 10,240 characters.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkDashVectorParametersDashVectorSchemaParameters(DaraModel):
    def __init__(
        self,
        name: main_models.UpdateEventStreamingRequestSinkSinkDashVectorParametersDashVectorSchemaParametersName = None,
        type: main_models.UpdateEventStreamingRequestSinkSinkDashVectorParametersDashVectorSchemaParametersType = None,
        value: main_models.UpdateEventStreamingRequestSinkSinkDashVectorParametersDashVectorSchemaParametersValue = None,
    ):
        # The name of the property.
        self.name = name
        # The DashVector property type.
        self.type = type
        # The property value.
        self.value = value

    def validate(self):
        if self.name:
            self.name.validate()
        if self.type:
            self.type.validate()
        if self.value:
            self.value.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['Name'] = self.name.to_map()

        if self.type is not None:
            result['Type'] = self.type.to_map()

        if self.value is not None:
            result['Value'] = self.value.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Name') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkDashVectorParametersDashVectorSchemaParametersName()
            self.name = temp_model.from_map(m.get('Name'))

        if m.get('Type') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkDashVectorParametersDashVectorSchemaParametersType()
            self.type = temp_model.from_map(m.get('Type'))

        if m.get('Value') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkDashVectorParametersDashVectorSchemaParametersValue()
            self.value = temp_model.from_map(m.get('Value'))

        return self

class UpdateEventStreamingRequestSinkSinkDashVectorParametersDashVectorSchemaParametersValue(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The property value.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkDashVectorParametersDashVectorSchemaParametersType(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The DashVector property type.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkDashVectorParametersDashVectorSchemaParametersName(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The name of the property.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkCustomizedKafkaParameters(DaraModel):
    def __init__(
        self,
        instance_id: str = None,
    ):
        # The instance ID of MSMQ for Apache Kafka.
        self.instance_id = instance_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        return self

class UpdateEventStreamingRequestSinkSinkCustomizedKafkaConnectorParameters(DaraModel):
    def __init__(
        self,
        connector_package_url: str = None,
        connector_parameters: main_models.UpdateEventStreamingRequestSinkSinkCustomizedKafkaConnectorParametersConnectorParameters = None,
        worker_parameters: Dict[str, Any] = None,
    ):
        # The download URL of the OSS file.
        self.connector_package_url = connector_package_url
        # The properties file in the current ZIP package.
        self.connector_parameters = connector_parameters
        # The instance configuration.
        self.worker_parameters = worker_parameters

    def validate(self):
        if self.connector_parameters:
            self.connector_parameters.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.connector_package_url is not None:
            result['ConnectorPackageUrl'] = self.connector_package_url

        if self.connector_parameters is not None:
            result['ConnectorParameters'] = self.connector_parameters.to_map()

        if self.worker_parameters is not None:
            result['WorkerParameters'] = self.worker_parameters

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConnectorPackageUrl') is not None:
            self.connector_package_url = m.get('ConnectorPackageUrl')

        if m.get('ConnectorParameters') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkCustomizedKafkaConnectorParametersConnectorParameters()
            self.connector_parameters = temp_model.from_map(m.get('ConnectorParameters'))

        if m.get('WorkerParameters') is not None:
            self.worker_parameters = m.get('WorkerParameters')

        return self

class UpdateEventStreamingRequestSinkSinkCustomizedKafkaConnectorParametersConnectorParameters(DaraModel):
    def __init__(
        self,
        config: Dict[str, Any] = None,
        name: str = None,
    ):
        # The connector configuration.
        self.config = config
        # The connector name.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.config is not None:
            result['Config'] = self.config

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Config') is not None:
            self.config = m.get('Config')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

class UpdateEventStreamingRequestSinkSinkApacheRocketMQCheckpointParameters(DaraModel):
    def __init__(
        self,
        consume_timestamp: main_models.UpdateEventStreamingRequestSinkSinkApacheRocketMQCheckpointParametersConsumeTimestamp = None,
        group: main_models.UpdateEventStreamingRequestSinkSinkApacheRocketMQCheckpointParametersGroup = None,
        instance_endpoint: str = None,
        instance_password: str = None,
        instance_username: str = None,
        network_type: str = None,
        security_group_id: str = None,
        topic: main_models.UpdateEventStreamingRequestSinkSinkApacheRocketMQCheckpointParametersTopic = None,
        v_switch_id: str = None,
        vpc_id: str = None,
    ):
        # The timestamp when the message is consumed.
        self.consume_timestamp = consume_timestamp
        # The group ID of the consumer group.
        self.group = group
        # The endpoint of the instance.
        self.instance_endpoint = instance_endpoint
        # The password for the username.
        self.instance_password = instance_password
        # The username required for authentication.
        self.instance_username = instance_username
        # The network type. Valid values:
        # 
        # - PublicNetwork
        # - PrivateNetwork
        self.network_type = network_type
        # The security group ID.
        self.security_group_id = security_group_id
        # The topic of the Apache RocketMQ instance.
        self.topic = topic
        # The vSwitch ID.
        self.v_switch_id = v_switch_id
        # The VPC ID.
        self.vpc_id = vpc_id

    def validate(self):
        if self.consume_timestamp:
            self.consume_timestamp.validate()
        if self.group:
            self.group.validate()
        if self.topic:
            self.topic.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.consume_timestamp is not None:
            result['ConsumeTimestamp'] = self.consume_timestamp.to_map()

        if self.group is not None:
            result['Group'] = self.group.to_map()

        if self.instance_endpoint is not None:
            result['InstanceEndpoint'] = self.instance_endpoint

        if self.instance_password is not None:
            result['InstancePassword'] = self.instance_password

        if self.instance_username is not None:
            result['InstanceUsername'] = self.instance_username

        if self.network_type is not None:
            result['NetworkType'] = self.network_type

        if self.security_group_id is not None:
            result['SecurityGroupId'] = self.security_group_id

        if self.topic is not None:
            result['Topic'] = self.topic.to_map()

        if self.v_switch_id is not None:
            result['VSwitchId'] = self.v_switch_id

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConsumeTimestamp') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkApacheRocketMQCheckpointParametersConsumeTimestamp()
            self.consume_timestamp = temp_model.from_map(m.get('ConsumeTimestamp'))

        if m.get('Group') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkApacheRocketMQCheckpointParametersGroup()
            self.group = temp_model.from_map(m.get('Group'))

        if m.get('InstanceEndpoint') is not None:
            self.instance_endpoint = m.get('InstanceEndpoint')

        if m.get('InstancePassword') is not None:
            self.instance_password = m.get('InstancePassword')

        if m.get('InstanceUsername') is not None:
            self.instance_username = m.get('InstanceUsername')

        if m.get('NetworkType') is not None:
            self.network_type = m.get('NetworkType')

        if m.get('SecurityGroupId') is not None:
            self.security_group_id = m.get('SecurityGroupId')

        if m.get('Topic') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkApacheRocketMQCheckpointParametersTopic()
            self.topic = temp_model.from_map(m.get('Topic'))

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        return self

class UpdateEventStreamingRequestSinkSinkApacheRocketMQCheckpointParametersTopic(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The name of the topic in the Apache RocketMQ instance.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkApacheRocketMQCheckpointParametersGroup(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The consumer group.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkApacheRocketMQCheckpointParametersConsumeTimestamp(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The timestamp.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkApacheKafkaParameters(DaraModel):
    def __init__(
        self,
        acks: str = None,
        bootstraps: str = None,
        compression_type: str = None,
        dynamic_topic: main_models.UpdateEventStreamingRequestSinkSinkApacheKafkaParametersDynamicTopic = None,
        headers: main_models.UpdateEventStreamingRequestSinkSinkApacheKafkaParametersHeaders = None,
        key: main_models.UpdateEventStreamingRequestSinkSinkApacheKafkaParametersKey = None,
        network_type: main_models.UpdateEventStreamingRequestSinkSinkApacheKafkaParametersNetworkType = None,
        sasl_mechanism: str = None,
        sasl_password: str = None,
        sasl_user: str = None,
        security_group_id: main_models.UpdateEventStreamingRequestSinkSinkApacheKafkaParametersSecurityGroupId = None,
        security_protocol: str = None,
        ssl_key_password: str = None,
        ssl_keystore_certificate_chain: str = None,
        ssl_keystore_key: main_models.UpdateEventStreamingRequestSinkSinkApacheKafkaParametersSslKeystoreKey = None,
        ssl_truststore_certificates: str = None,
        topic: str = None,
        v_switch_ids: main_models.UpdateEventStreamingRequestSinkSinkApacheKafkaParametersVSwitchIds = None,
        value: main_models.UpdateEventStreamingRequestSinkSinkApacheKafkaParametersValue = None,
        vpc_id: main_models.UpdateEventStreamingRequestSinkSinkApacheKafkaParametersVpcId = None,
    ):
        # The Kafka write acknowledgment mode. Valid values:
        # - acks=0: No response from the server is required. This mode provides high performance but has a high risk of data loss.
        # - acks=1: A response is returned after the primary node successfully writes the data. This mode provides medium performance and has a medium risk of data loss. Data may be lost if the primary node goes down.
        # - acks=all: A response is returned after the primary node successfully writes the data and the secondary nodes successfully synchronize the data. This mode provides low performance but high data security. Data is lost only if both the primary and secondary nodes go down.
        self.acks = acks
        # The initial endpoint of the Kafka cluster.
        self.bootstraps = bootstraps
        # The compression type.
        self.compression_type = compression_type
        # Specifies the target topic routing policy for messages. If both the Topic and DynamicTopic parameters are specified, the value of the DynamicTopic parameter takes precedence. The following two configuration modes are supported:
        #     1. **Static constant mode**: Enter a fixed topic name string (for example, "order_created"). All messages are sent to this topic.
        #     2. **Dynamic extraction mode**: Enter a standard JSONPath expression (for example, "$.user.id" or "$.metadata.category"). The system parses the upstream message body and extracts the value of the matched field as the target topic name.
        self.dynamic_topic = dynamic_topic
        # The message headers.
        self.headers = headers
        # The message key.
        self.key = key
        # The network type.
        self.network_type = network_type
        # The Kafka SASL authentication mechanism.
        self.sasl_mechanism = sasl_mechanism
        # The password for Kafka SASL authentication.
        self.sasl_password = sasl_password
        # The username for Kafka SASL authentication.
        self.sasl_user = sasl_user
        # The security group ID.
        self.security_group_id = security_group_id
        # The Kafka security protocol type. Valid values:
        # - SASL_SSL
        # - PLAINTEXT
        # - SASL_PLAINTEXT
        self.security_protocol = security_protocol
        # [Required for encrypted private keys] The Kafka client private key password. This password is required when the client private key is encrypted (that is, the PEM file contains the \"Proc-Type: 4,ENCRYPTED\" or \"ENCRYPTED\" tag). Leave this parameter empty if the private key is not encrypted. Note: This password is used only to decrypt the private key and is unrelated to Kafka authentication.
        self.ssl_key_password = ssl_key_password
        # [Required for mutual authentication] The Kafka client certificate chain. This parameter is required when mutual SSL authentication (ssl.client.auth=required) is enabled on the Kafka server. Format requirements: Base64-encoded PEM format, including the client certificate and the complete certificate chain (client certificate first, followed by intermediate CA certificates, and root CA certificate optional). Note: Ensure that each PEM file content starts with \"-----BEGIN CERTIFICATE-----\" and ends with \"-----END CERTIFICATE-----\", and encode the concatenated content in Base64.
        self.ssl_keystore_certificate_chain = ssl_keystore_certificate_chain
        # [Required for bidirectional authentication] The SSL private key configuration object. You must provide the client private key when bidirectional SSL authentication is enabled on the Kafka server. The key only supports the KMS pattern. Specify the Key Management Service (KMS) EPS resource that stores the private key by using KmsArn. The system retrieves the private key content from KMS only in memory to ensure higher security. Configuration example: {"KmsArn": "acs:kms:cn-hangzhou:123456789:secret/ssl-key-xxxx", "KmsSecretValueKey": "keystore_private_key"}.
        self.ssl_keystore_key = ssl_keystore_key
        # [Required for SSL scenarios] The trust certificates for the Kafka server. They are used to authenticate the validity of the Kafka broker SSL certificate and prevent man-in-the-middle attacks. Format requirements: PEM format with Base64 encoding, which typically includes the CA certificate or the server certificate of the Kafka server. Example: Perform Base64 encoding on the content of the CA certificate PEM file, ensuring that it starts with \"-----BEGIN CERTIFICATE-----\" and ends with \"-----END CERTIFICATE-----\". If Kafka uses a self-signed certificate, you must provide the CA certificate that issued the certificate.
        self.ssl_truststore_certificates = ssl_truststore_certificates
        # The topic name.
        self.topic = topic
        # The vSwitch IDs of the Kafka source.
        self.v_switch_ids = v_switch_ids
        # The message body.
        self.value = value
        # The ID of the VPC.
        self.vpc_id = vpc_id

    def validate(self):
        if self.dynamic_topic:
            self.dynamic_topic.validate()
        if self.headers:
            self.headers.validate()
        if self.key:
            self.key.validate()
        if self.network_type:
            self.network_type.validate()
        if self.security_group_id:
            self.security_group_id.validate()
        if self.ssl_keystore_key:
            self.ssl_keystore_key.validate()
        if self.v_switch_ids:
            self.v_switch_ids.validate()
        if self.value:
            self.value.validate()
        if self.vpc_id:
            self.vpc_id.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.acks is not None:
            result['Acks'] = self.acks

        if self.bootstraps is not None:
            result['Bootstraps'] = self.bootstraps

        if self.compression_type is not None:
            result['CompressionType'] = self.compression_type

        if self.dynamic_topic is not None:
            result['DynamicTopic'] = self.dynamic_topic.to_map()

        if self.headers is not None:
            result['Headers'] = self.headers.to_map()

        if self.key is not None:
            result['Key'] = self.key.to_map()

        if self.network_type is not None:
            result['NetworkType'] = self.network_type.to_map()

        if self.sasl_mechanism is not None:
            result['SaslMechanism'] = self.sasl_mechanism

        if self.sasl_password is not None:
            result['SaslPassword'] = self.sasl_password

        if self.sasl_user is not None:
            result['SaslUser'] = self.sasl_user

        if self.security_group_id is not None:
            result['SecurityGroupId'] = self.security_group_id.to_map()

        if self.security_protocol is not None:
            result['SecurityProtocol'] = self.security_protocol

        if self.ssl_key_password is not None:
            result['SslKeyPassword'] = self.ssl_key_password

        if self.ssl_keystore_certificate_chain is not None:
            result['SslKeystoreCertificateChain'] = self.ssl_keystore_certificate_chain

        if self.ssl_keystore_key is not None:
            result['SslKeystoreKey'] = self.ssl_keystore_key.to_map()

        if self.ssl_truststore_certificates is not None:
            result['SslTruststoreCertificates'] = self.ssl_truststore_certificates

        if self.topic is not None:
            result['Topic'] = self.topic

        if self.v_switch_ids is not None:
            result['VSwitchIds'] = self.v_switch_ids.to_map()

        if self.value is not None:
            result['Value'] = self.value.to_map()

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Acks') is not None:
            self.acks = m.get('Acks')

        if m.get('Bootstraps') is not None:
            self.bootstraps = m.get('Bootstraps')

        if m.get('CompressionType') is not None:
            self.compression_type = m.get('CompressionType')

        if m.get('DynamicTopic') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkApacheKafkaParametersDynamicTopic()
            self.dynamic_topic = temp_model.from_map(m.get('DynamicTopic'))

        if m.get('Headers') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkApacheKafkaParametersHeaders()
            self.headers = temp_model.from_map(m.get('Headers'))

        if m.get('Key') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkApacheKafkaParametersKey()
            self.key = temp_model.from_map(m.get('Key'))

        if m.get('NetworkType') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkApacheKafkaParametersNetworkType()
            self.network_type = temp_model.from_map(m.get('NetworkType'))

        if m.get('SaslMechanism') is not None:
            self.sasl_mechanism = m.get('SaslMechanism')

        if m.get('SaslPassword') is not None:
            self.sasl_password = m.get('SaslPassword')

        if m.get('SaslUser') is not None:
            self.sasl_user = m.get('SaslUser')

        if m.get('SecurityGroupId') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkApacheKafkaParametersSecurityGroupId()
            self.security_group_id = temp_model.from_map(m.get('SecurityGroupId'))

        if m.get('SecurityProtocol') is not None:
            self.security_protocol = m.get('SecurityProtocol')

        if m.get('SslKeyPassword') is not None:
            self.ssl_key_password = m.get('SslKeyPassword')

        if m.get('SslKeystoreCertificateChain') is not None:
            self.ssl_keystore_certificate_chain = m.get('SslKeystoreCertificateChain')

        if m.get('SslKeystoreKey') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkApacheKafkaParametersSslKeystoreKey()
            self.ssl_keystore_key = temp_model.from_map(m.get('SslKeystoreKey'))

        if m.get('SslTruststoreCertificates') is not None:
            self.ssl_truststore_certificates = m.get('SslTruststoreCertificates')

        if m.get('Topic') is not None:
            self.topic = m.get('Topic')

        if m.get('VSwitchIds') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkApacheKafkaParametersVSwitchIds()
            self.v_switch_ids = temp_model.from_map(m.get('VSwitchIds'))

        if m.get('Value') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkApacheKafkaParametersValue()
            self.value = temp_model.from_map(m.get('Value'))

        if m.get('VpcId') is not None:
            temp_model = main_models.UpdateEventStreamingRequestSinkSinkApacheKafkaParametersVpcId()
            self.vpc_id = temp_model.from_map(m.get('VpcId'))

        return self

class UpdateEventStreamingRequestSinkSinkApacheKafkaParametersVpcId(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The ID of the VPC.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkApacheKafkaParametersValue(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The message body.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkApacheKafkaParametersVSwitchIds(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The vSwitch IDs of the Kafka source.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkApacheKafkaParametersSslKeystoreKey(DaraModel):
    def __init__(
        self,
        kms_arn: str = None,
        kms_secret_value_key: str = None,
    ):
        # [Required] The ARN of the KMS resource that stores the SSL private key. This ARN is used to locate the KMS instance that stores the client private key. Format example: \"acs:kms:cn-hangzhou:123456789:secret/ssl-keystore-key-xxxx\". How to obtain: View the ARN information of the corresponding key in the KMS console.
        self.kms_arn = kms_arn
        # [KMS KV mode] The key name in the KMS secret. When the secret stored in KMS uses a key-value (KV) structure, specify this parameter to indicate the key corresponding to the SSL private key. Example: If the KMS secret is \"{"ssl_keystore_key":"-----BEGIN PRIVATE KEY-----...","ssl_truststore_key":"..."}\", enter \"ssl_keystore_key\". If the KMS secret uses the plaintext mode (directly storing the PEM content of the private key), leave this parameter empty.
        self.kms_secret_value_key = kms_secret_value_key

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.kms_arn is not None:
            result['KmsArn'] = self.kms_arn

        if self.kms_secret_value_key is not None:
            result['KmsSecretValueKey'] = self.kms_secret_value_key

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('KmsArn') is not None:
            self.kms_arn = m.get('KmsArn')

        if m.get('KmsSecretValueKey') is not None:
            self.kms_secret_value_key = m.get('KmsSecretValueKey')

        return self

class UpdateEventStreamingRequestSinkSinkApacheKafkaParametersSecurityGroupId(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The security group ID.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkApacheKafkaParametersNetworkType(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The network type.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkApacheKafkaParametersKey(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The message key.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkApacheKafkaParametersHeaders(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation format. Default value: CONSTANT.
        self.form = form
        # The template style.
        self.template = template
        # The message headers.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestSinkSinkApacheKafkaParametersDynamicTopic(DaraModel):
    def __init__(
        self,
        form: str = None,
        template: str = None,
        value: str = None,
    ):
        # The transformation type. Valid values:
        # - CONSTANT: a fixed value.
        # - JSONPATH: extracted from the upstream based on the path.
        self.form = form
        # The template.
        self.template = template
        # The value.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.form is not None:
            result['Form'] = self.form

        if self.template is not None:
            result['Template'] = self.template

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Form') is not None:
            self.form = m.get('Form')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class UpdateEventStreamingRequestRunOptions(DaraModel):
    def __init__(
        self,
        batch_window: main_models.UpdateEventStreamingRequestRunOptionsBatchWindow = None,
        business_option: main_models.UpdateEventStreamingRequestRunOptionsBusinessOption = None,
        dead_letter_queue: main_models.UpdateEventStreamingRequestRunOptionsDeadLetterQueue = None,
        errors_tolerance: str = None,
        maximum_tasks: int = None,
        retry_strategy: main_models.UpdateEventStreamingRequestRunOptionsRetryStrategy = None,
        throttling: int = None,
    ):
        # The batch window.
        self.batch_window = batch_window
        # The business options.
        self.business_option = business_option
        # Specifies whether to enable the dead-letter queue. By default, the dead-letter queue is disabled, and messages that exceed the retry policy are discarded.
        self.dead_letter_queue = dead_letter_queue
        # The error tolerance policy. Valid values: NONE (does not tolerate errors) and ALL (tolerates all errors).
        self.errors_tolerance = errors_tolerance
        # The concurrency.
        self.maximum_tasks = maximum_tasks
        # The retry strategy used when event delivery fails.
        self.retry_strategy = retry_strategy
        # The throttling value.
        self.throttling = throttling

    def validate(self):
        if self.batch_window:
            self.batch_window.validate()
        if self.business_option:
            self.business_option.validate()
        if self.dead_letter_queue:
            self.dead_letter_queue.validate()
        if self.retry_strategy:
            self.retry_strategy.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.batch_window is not None:
            result['BatchWindow'] = self.batch_window.to_map()

        if self.business_option is not None:
            result['BusinessOption'] = self.business_option.to_map()

        if self.dead_letter_queue is not None:
            result['DeadLetterQueue'] = self.dead_letter_queue.to_map()

        if self.errors_tolerance is not None:
            result['ErrorsTolerance'] = self.errors_tolerance

        if self.maximum_tasks is not None:
            result['MaximumTasks'] = self.maximum_tasks

        if self.retry_strategy is not None:
            result['RetryStrategy'] = self.retry_strategy.to_map()

        if self.throttling is not None:
            result['Throttling'] = self.throttling

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BatchWindow') is not None:
            temp_model = main_models.UpdateEventStreamingRequestRunOptionsBatchWindow()
            self.batch_window = temp_model.from_map(m.get('BatchWindow'))

        if m.get('BusinessOption') is not None:
            temp_model = main_models.UpdateEventStreamingRequestRunOptionsBusinessOption()
            self.business_option = temp_model.from_map(m.get('BusinessOption'))

        if m.get('DeadLetterQueue') is not None:
            temp_model = main_models.UpdateEventStreamingRequestRunOptionsDeadLetterQueue()
            self.dead_letter_queue = temp_model.from_map(m.get('DeadLetterQueue'))

        if m.get('ErrorsTolerance') is not None:
            self.errors_tolerance = m.get('ErrorsTolerance')

        if m.get('MaximumTasks') is not None:
            self.maximum_tasks = m.get('MaximumTasks')

        if m.get('RetryStrategy') is not None:
            temp_model = main_models.UpdateEventStreamingRequestRunOptionsRetryStrategy()
            self.retry_strategy = temp_model.from_map(m.get('RetryStrategy'))

        if m.get('Throttling') is not None:
            self.throttling = m.get('Throttling')

        return self

class UpdateEventStreamingRequestRunOptionsRetryStrategy(DaraModel):
    def __init__(
        self,
        maximum_event_age_in_seconds: int = None,
        maximum_retry_attempts: int = None,
        push_retry_strategy: str = None,
    ):
        # The maximum retry time.
        self.maximum_event_age_in_seconds = maximum_event_age_in_seconds
        # The maximum number of retry attempts.
        self.maximum_retry_attempts = maximum_retry_attempts
        # The retry strategy. Valid values: BACKOFF_RETRY (backoff retry) and EXPONENTIAL_DECAY_RETRY (exponential decay retry).
        self.push_retry_strategy = push_retry_strategy

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.maximum_event_age_in_seconds is not None:
            result['MaximumEventAgeInSeconds'] = self.maximum_event_age_in_seconds

        if self.maximum_retry_attempts is not None:
            result['MaximumRetryAttempts'] = self.maximum_retry_attempts

        if self.push_retry_strategy is not None:
            result['PushRetryStrategy'] = self.push_retry_strategy

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MaximumEventAgeInSeconds') is not None:
            self.maximum_event_age_in_seconds = m.get('MaximumEventAgeInSeconds')

        if m.get('MaximumRetryAttempts') is not None:
            self.maximum_retry_attempts = m.get('MaximumRetryAttempts')

        if m.get('PushRetryStrategy') is not None:
            self.push_retry_strategy = m.get('PushRetryStrategy')

        return self

class UpdateEventStreamingRequestRunOptionsDeadLetterQueue(DaraModel):
    def __init__(
        self,
        arn: str = None,
        network: str = None,
        security_group_id: str = None,
        v_switch_ids: str = None,
        vpc_id: str = None,
    ):
        # The ARN of the dead-letter queue.
        self.arn = arn
        # The network type of the dead-letter queue. Valid values:
        # - PrivateNetwork
        # - PublicNetwork
        self.network = network
        # The ID of the security group to which the instance of the dead-letter queue belongs.
        self.security_group_id = security_group_id
        # The ID of the vSwitch where the dead-letter queue resides.
        self.v_switch_ids = v_switch_ids
        # The ID of the VPC where the dead-letter queue resides.
        self.vpc_id = vpc_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.arn is not None:
            result['Arn'] = self.arn

        if self.network is not None:
            result['Network'] = self.network

        if self.security_group_id is not None:
            result['SecurityGroupId'] = self.security_group_id

        if self.v_switch_ids is not None:
            result['VSwitchIds'] = self.v_switch_ids

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Arn') is not None:
            self.arn = m.get('Arn')

        if m.get('Network') is not None:
            self.network = m.get('Network')

        if m.get('SecurityGroupId') is not None:
            self.security_group_id = m.get('SecurityGroupId')

        if m.get('VSwitchIds') is not None:
            self.v_switch_ids = m.get('VSwitchIds')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        return self

class UpdateEventStreamingRequestRunOptionsBusinessOption(DaraModel):
    def __init__(
        self,
        business_mode: str = None,
        max_capacity_unit_count: int = None,
        min_capacity_unit_count: int = None,
    ):
        # The business mode.
        self.business_mode = business_mode
        # The maximum number of capacity units.
        self.max_capacity_unit_count = max_capacity_unit_count
        # The minimum number of capacity units.
        self.min_capacity_unit_count = min_capacity_unit_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.business_mode is not None:
            result['BusinessMode'] = self.business_mode

        if self.max_capacity_unit_count is not None:
            result['MaxCapacityUnitCount'] = self.max_capacity_unit_count

        if self.min_capacity_unit_count is not None:
            result['MinCapacityUnitCount'] = self.min_capacity_unit_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessMode') is not None:
            self.business_mode = m.get('BusinessMode')

        if m.get('MaxCapacityUnitCount') is not None:
            self.max_capacity_unit_count = m.get('MaxCapacityUnitCount')

        if m.get('MinCapacityUnitCount') is not None:
            self.min_capacity_unit_count = m.get('MinCapacityUnitCount')

        return self

class UpdateEventStreamingRequestRunOptionsBatchWindow(DaraModel):
    def __init__(
        self,
        count_based_window: int = None,
        time_based_window: int = None,
    ):
        # The maximum number of events that the window can hold. When this threshold is reached, data in the window is pushed downstream. If multiple windows exist, the push is triggered when any window reaches the threshold.
        self.count_based_window = count_based_window
        # The maximum time window in seconds for holding events. When this threshold is reached, data in the window is pushed downstream. If multiple windows exist, the push is triggered when any window reaches the threshold.
        self.time_based_window = time_based_window

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.count_based_window is not None:
            result['CountBasedWindow'] = self.count_based_window

        if self.time_based_window is not None:
            result['TimeBasedWindow'] = self.time_based_window

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CountBasedWindow') is not None:
            self.count_based_window = m.get('CountBasedWindow')

        if m.get('TimeBasedWindow') is not None:
            self.time_based_window = m.get('TimeBasedWindow')

        return self

