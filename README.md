# Harbor 1.4 offline smoke tasks

Two minimal [Harbor](https://github.com/laude-institute/harbor) 1.4 task packages used to check the local toolchain. They are feasibility samples, not a deliverable for any client order. All task content is synthetic.

## What is here

- `shared/` — shared verifier (`environment_mode = "shared"`). The environment is built from `python:3.12-slim`, then run with Docker Compose `services.main.network_mode: none` and `build.network: none`. One test writes `/app/answer.txt`; another asserts that an external TCP connection fails.
- `separate/` — separate verifier (`environment_mode = "separate"`). The task declares `artifacts = ["/app"]`, so the agent's `/app` directory is handed to a fresh verifier container after the agent finishes. The verifier runs the tests there.

## Verified results

Run from this repository root with Harbor 0.31.0 and Docker 29.1.3 (Ubuntu 24.04):

```bash
harbor run -p . -a oracle -i shared
harbor run -p . -a nop    -i shared
harbor run -p . -a oracle -i separate
harbor run -p . -a nop    -i separate
```

Observed rewards: oracle `1.0` for both variants, nop `0.0` for both variants.

## Notes

- On this host, Harbor 0.31's Docker provider rejects `network_mode = "no-network"` and `network_mode = "allowlist"` for the task environment. The actual isolation is therefore declared in `environment/docker-compose.yaml` (`network_mode: none`, `build.network: none`) and checked by a test in the shared variant.
- `build.network: none` means the build must not fetch dependencies. The base image `python:3.12-slim` must already be available to the builder. There is no `pip` or `apt` step in these images.
- The verifier in `separate/` uses Python's `unittest`; no test framework is installed in the agent image.
- These examples intentionally keep the verifier logic tiny. They were used to confirm that:
  1. Harbor 1.4 task discovery and `task.toml` validation work;
  2. oracle passes and nop fails;
  3. a directory artifact reaches a separate verifier;
  4. Compose-level network isolation holds at runtime.

## License

MIT. See `LICENSE`.
