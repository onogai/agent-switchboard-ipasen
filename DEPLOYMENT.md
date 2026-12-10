# Switchboard deployment (POC)

Upstream: [boraita/ipasen_mcp](https://github.com/boraita/ipasen_mcp), imported at
`b16298df85657fc1abff980fce3e4924ddf7281b` under its original MIT license.
The upstream server, contracts and tests remain unchanged.

## Build and authorize

```sh
docker compose build
docker compose run --rm --no-deps ipasen python configure.py
docker compose up -d
```

Enter credentials and, if requested, the 2FA code in the local terminal.
The named volume persists credentials, device trust, session and digest checkpoints.
Do not delete the volume unless intentionally resetting the integration.
For correcting credentials, stop the service and remove only the credentials file
from the volume using a one-off container, then repeat setup.

## Connect

The endpoint on the Docker host is `http://127.0.0.1:18801/mcp`.
If Switchboard runs in another container, join the service to its private Docker
network and use `http://ipasen:8000/mcp`, or configure an appropriate private host
address. The default loopback binding is deliberately not reachable from other
containers via the host LAN address.

Register as an untrusted Streamable HTTP upstream. Approve only required read tools
and optionally the local digest checkpoint tool `mark_digested`. Do not grant
login/logout or school mutation tools to agents. Grant `read_attachment` to agents that need
PDF text; reserve `get_attachment` for deterministic file-forwarding profiles. A 1 MiB file
expands to about 1.34 MiB of Base64 before MCP overhead. Check Gateway/Executor limits and
artifact retention before enabling binary transfer. Real-account download and end-to-end
transfer tests remain pending. Never expose this unauthenticated
endpoint to the internet or a public-data runner. Keep access and logs private:
messages may contain children's personal data and credentials.

Run only one service instance per state volume. Stop the service before repeating
interactive login to avoid concurrent state changes.

## Tests

```sh
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

Original stdio remains available via `python server.py`.
Native HTTP also works without Docker via `python run_http.py`.
Real-account authorization and Switchboard connectivity must be validated locally.
