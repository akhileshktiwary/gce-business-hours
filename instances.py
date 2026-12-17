import argparse

from google.cloud import compute_v1


def main() -> None:
    parser = argparse.ArgumentParser(description="Start or stop labelled VM instances.")
    parser.add_argument("--project", required=True)
    parser.add_argument("--zone", required=True)
    parser.add_argument("action", choices=("start", "stop"))
    parser.add_argument("--apply", action="store_true", help="Submit the VM operation.")
    args = parser.parse_args()

    client = compute_v1.InstancesClient()
    request = compute_v1.ListInstancesRequest(
        project=args.project,
        zone=args.zone,
        filter='labels.schedule = "business-hours"',
    )
    instances = sorted(client.list(request=request), key=lambda item: item.name)
    if not instances:
        print("No instances matched labels.schedule=business-hours.")
        return

    for instance in instances:
        print(f"{'APPLY' if args.apply else 'DRY RUN'} {args.action} {instance.name} ({instance.status})")
        if not args.apply:
            continue
        operation = getattr(client, args.action)(
            request=compute_v1.StopInstanceRequest(
                project=args.project, zone=args.zone, instance=instance.name
            )
            if args.action == "stop"
            else compute_v1.StartInstanceRequest(
                project=args.project, zone=args.zone, instance=instance.name
            )
        )
        operation.result()


if __name__ == "__main__":
    main()
