# MOZI-TEMP product preview

[Download the Apple silicon macOS preview](https://github.com/infopg/cki-task-evidence-packet/releases/tag/v0.2.0-preview.2).

MOZI-TEMP connects to a model to help with a task and records a task evidence packet for each completed turn. The package includes the application, runtime, a synthetic inspection example, and third-party license notices.

## Start a task

Extract the archive and open a terminal in the extracted `MOZI-TEMP` directory. Start a local OpenAI-compatible model service, make a model available, then run:

```sh
./bin/mozi-temp start --workspace ./my-task --model MODEL_ID --prompt "Your task"
./bin/mozi-temp resume --workspace ./my-task --prompt "A follow-up question"
```

Replace `MODEL_ID` with a model available at your endpoint. The default endpoint is `http://127.0.0.1:11434/v1`. To use another OpenAI-compatible endpoint, specify `--base-url https://YOUR_ENDPOINT/v1` on the start command and, if required, set `MOZI_API_KEY` in your shell. The model service and credentials are not included. Review your material and the provider's terms before sending information to a hosted service.

Add `--input /path/to/file` to include a UTF-8 text file. Each completed turn stores its request, response, and evidence packet under `.mozi-task/turns` in the workspace. A later turn links to the previous packet. Review generated claims against their sources.

## Local model restriction

Use `--local-only` on start to require a loopback model endpoint. Explicit local model requests in the prompt also enable the restriction. It persists on resume. Remote endpoints are blocked before the model process starts, including title generation. Start a new workspace with a loopback endpoint if the existing workspace uses a remote provider.

A request to avoid web search alone does not require a local model. A loopback endpoint can itself forward requests, so check the service configuration.

## File tasks

Add `--allow-tools` when the task needs file or command operations and your model supports tool calling. Tool actions run without interactive approval, with the permissions of your user account. The default tools can read, write, edit, and search files and execute shell commands. Add `--all-tools` alongside `--allow-tools` to expose the full direct-tool set.

## Synthetic inspection

To run the self-contained fictional example without configuring a model:

```sh
./bin/mozi-temp demo-start --workspace ./inspection
./bin/mozi-temp demo-resume --workspace ./inspection
```

The example uses fixed local responses. General task commands use the model and endpoint you configure.

## Scope

The preview was tested on Apple silicon macOS using an isolated workspace. A local model created a synthetic report, generated an evidence packet, and continued the task in a new process. Hosted-provider compatibility has not been individually verified. The package is a preview and is not notarized as a macOS app; macOS security settings may require you to explicitly allow a downloaded component.

See the archive's README and `licenses` directory for setup, usage, and third-party source and license notices.
