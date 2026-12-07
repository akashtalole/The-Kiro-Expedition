// Deny by default. Permit one principal and action for synthetic records after confirmation.
permit (
  principal == Agent::"workshop-agent",
  action == Action::"archive_record",
  resource in RecordGroup::"synthetic-workshop"
)
when {
  context.confirmed == true &&
  context.session_isolated == true
};
