from asyncio import sleep
from polls.models import Question
from django.http import HttpResponse
from dbos import DBOS
from dbos import SetWorkflowID
import uuid


def index(request):
    return HttpResponse("Hello, world. You're at the polls index.")


async def callWorkflow(request):
    with SetWorkflowID(
        str(uuid.uuid4()),
    ):
        await DBOS.start_workflow_async(workflow)
    return HttpResponse("wait for the error")


@DBOS.workflow()
async def workflow():
    res = await step()
    return {"result": res}


@DBOS.step()
async def step():
    await sleep(5)
    return await Question.objects.filter(pk=1).afirst()
