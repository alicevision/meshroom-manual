# Render farms

Meshroom can send the nodes of a project to a render farm, instead of computing them on your computer.
Each chunk of a node can then run on a different computer, at the same time.

The program that sends the nodes to a farm is called a **submitter**.

## Submit a project

When a submitter is installed, a **Submit** button appears next to the **Compute** button.

- Click **Submit**, or use **Process > Submit All Nodes**, to send all the nodes.
- Select a node and click the **Submit** button above it to send this node and the nodes it needs.
- Use **Process > Submitter Selection** to choose the submitter, if you have several.

Meshroom saves the project before sending it.
The project and its cache folder must be on a storage that the farm computers can read.

Submitted nodes show their state like local nodes.
The **Exec Mode** column of the {doc}`Task Manager </user-guide/other-panels>` shows `EXTERN` for them.
Use the Task Manager to pause, resume, interrupt or restart the job, if the submitter supports it.

From the command line, use `meshroom_batch --submit` or {doc}`/command-line/submit`.

## Available submitters

| Submitter | Where to get it |
|---|---|
| **LocalFarm** | Included in Meshroom. Runs the jobs in the background on this computer. Linux only. |
| **Tractor** (Pixar) | In the [mrSubmitters](https://github.com/meshroomHub/mrSubmitters) plugin. |

To use a submitter by default, set its name in the `MESHROOM_DEFAULT_SUBMITTER` environment variable.

## Local farm

:::{note}
The local farm only works on Linux for now.
It may not be included in every Meshroom build.
:::

The local farm runs the nodes in the background, one task after the other.
You can close Meshroom while the job runs, and open the project later to see the results.

1. Start the local farm:

   ```bash
   meshroom_localfarm start
   ```

2. In Meshroom, select **LocalFarm** in **Process > Submitter Selection**, and click **Submit**.
3. Stop the local farm when you do not need it anymore:

   ```bash
   meshroom_localfarm stop
   ```

The local farm writes its logs in `~/.local_farm`.
Set the `MR_LOCAL_FARM_PATH` environment variable to use another folder.
See {doc}`/command-line/localfarm`.

## Write a submitter

A submitter is a Python class that inherits from `BaseSubmitter`.
It is loaded from a plugin, like nodes, see {doc}`/user-guide/plugins`.
You can also add its folder to the `MESHROOM_SUBMITTERS_PATH` environment variable.

```text
myFarmPlugin/
└── meshroom/
    └── mySubmitter/
        ├── __init__.py
        └── myFarmSubmitter.py
```

```python
from meshroom.core.submitter import BaseSubmitter, BaseSubmittedJob, SubmitterOptions, SubmitterOptionsEnum


class MyFarmSubmitter(BaseSubmitter):
    _name = "MyFarm"
    # What the submitter can do: retrieve a job, interrupt it, resume it...
    _options = SubmitterOptions(SubmitterOptionsEnum.RETRIEVE, SubmitterOptionsEnum.INTERRUPT_JOB)

    def createJob(self, orderedTasks, filepath, submitLabel="{projectName}"):
        # Create one task for each node, or for each chunk of a node, in the order given by orderedTasks.
        # Each task runs: meshroom_compute <filepath> --node <nodeName> --extern [--iteration <chunk>]
        # Return a BaseSubmittedJob, or None if the submission failed.
        ...

    def retrieveJob(self, jobId) -> BaseSubmittedJob:
        # Return the job with this id, to show its state in Meshroom.
        ...
```

`BaseSubmittedJob` has methods to stop, skip or restart a task, and to pause, resume or interrupt the job.
Implement the ones your farm supports.

For complete examples, see the LocalFarm submitter in the [Meshroom repository](https://github.com/alicevision/Meshroom/tree/develop/meshroom/submitters/localFarm) and the Tractor submitter in [mrSubmitters](https://github.com/meshroomHub/mrSubmitters).
