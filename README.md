# UnlimitedBD AI Broker

Created and owned by Shoukhin.

Route a request through an explicit backend policy using health, capacity, capability and quota observations, with auditable refusals.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Run the included synthetic example. Supply your own authorized JSON input to the same command.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: A policy with permitted backend IDs and allowed task classes, a requested task and backend observations.

Output: Ordered eligible route candidates and per-backend denial reasons; no actual model invocation.

Limitations: Offline policy decision application. Caller-supplied health, quota and capability labels must be trustworthy. Does not contact models, authorize side effects, execute prompts or guarantee availability.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#LocalAi #ModelRouting #Policy #Broker #AiOrchestration #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
