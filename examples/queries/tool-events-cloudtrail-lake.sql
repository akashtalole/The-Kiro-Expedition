SELECT eventTime, userIdentity.arn, eventName, errorCode, requestID
FROM example_event_data_store
WHERE eventSource IN ('bedrock.amazonaws.com', 'lambda.amazonaws.com')
  AND eventTime > date_add('hour', -1, current_timestamp)
  AND (errorCode IS NOT NULL OR eventName = 'InvokeAgent')
ORDER BY eventTime DESC
LIMIT 100;
