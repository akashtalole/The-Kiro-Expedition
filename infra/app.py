#!/usr/bin/env python3
"""Credential-free CDK application entry point."""

import aws_cdk as cdk
from expedition_stack import ExpeditionStack

app = cdk.App()
region = app.node.try_get_context("aws_region") or "us-east-1"
foundation_model = app.node.try_get_context("foundation_model")
if not foundation_model:
    raise ValueError("CDK context foundation_model is required")

ExpeditionStack(
    app,
    "KiroExpeditionStack",
    region_name=region,
    foundation_model=foundation_model,
    description="Secure-by-default AWS agentic security workshop resources",
)
app.synth()
