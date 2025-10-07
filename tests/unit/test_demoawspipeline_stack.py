import aws_cdk as core
import aws_cdk.assertions as assertions

from demoawspipeline.demoawspipeline_stack import DemoawspipelineStack

# example tests. To run these tests, uncomment this file along with the example
# resource in demoawspipeline/demoawspipeline_stack.py
def test_sqs_queue_created():
    app = core.App()
    stack = DemoawspipelineStack(app, "demoawspipeline")
    template = assertions.Template.from_stack(stack)

#     template.has_resource_properties("AWS::SQS::Queue", {
#         "VisibilityTimeout": 300
#     })
