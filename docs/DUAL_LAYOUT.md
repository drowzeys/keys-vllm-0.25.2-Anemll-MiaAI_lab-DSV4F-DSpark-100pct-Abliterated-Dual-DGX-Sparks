# Dual-serve layout (example)

Typical dual role on a DGX Spark fleet (adjust to your fabric):

| Role | Recipe | Topology | API |
|------|--------|----------|-----|
| **DSV4F DSpark (primary)** | MiaAI 2× + Anemll image (this repo) | head + worker over RoCEv2 | `http://<HEAD>:8888/v1` |
| Optional secondary model | separate recipe | remaining nodes | separate port |

Do not commit real fabric IPs. Put them only in local `recipe-2x/.env.dspark`.
