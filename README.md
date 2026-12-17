# Compute Engine business-hours schedule

Starts or stops Compute Engine instances in one zone when they carry the label `schedule=business-hours`. This is a small building block for a Cloud Scheduler job; it does not create the schedule itself.

## Run it

Use Python 3.11+, install `requirements.txt`, authenticate with Application Default Credentials, and pass an explicit project and zone.

```sh
python instances.py --project my-project --zone asia-south1-a start
python instances.py --project my-project --zone asia-south1-a stop --apply
```

Without `--apply`, the script only prints matching instances. Stopping a VM can interrupt work and attached disks may still incur charges. Use a dedicated label and test with one disposable instance.
