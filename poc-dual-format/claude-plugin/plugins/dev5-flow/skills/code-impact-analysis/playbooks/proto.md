# Playbook — Proto / gRPC

Use when change type is **Proto / gRPC** or any ticket that renames/deletes/adds RPC or message fields.

## Extra checklist

```
Proto playbook:
- [ ] 1. Locate .proto file, package, service, rpc, field numbers
- [ ] 2. Note Java package / outer class (jp.drjoy.core.autogen.grpc.*)
- [ ] 3. Grep XxxGrpc + rpc method name workspace-wide
- [ ] 4. Map each SERVER: rpc/server/*GrpcServer.java
- [ ] 5. Map each CLIENT: @GrpcClient, *BlockingStub, front Service wrappers
- [ ] 6. REST surface: Controller → front Service → stub (if any)
- [ ] 7. Batch/recovery callers of same RPC
- [ ] 8. Compatibility table filled
- [ ] 9. Deploy order: protobuf → domain server → clients/front → batch
```

## Compatibility quick table

| Change | Compatible? | Risk floor |
|--------|-------------|------------|
| Add optional field | Usually yes | Medium |
| Add new RPC | Yes | Medium |
| Rename field (same number) | No | High |
| Change field number / type | No | High |
| Delete field | Risky | High |
| Rename / delete RPC | No | High |

## Report must include

- **Confirmed** consumer list (service + file)
- Dual-RPC / deprecation plan if breaking rename
- Section `## 3. Phạm vi ảnh hưởng` → API gRPC + REST if exposed

## Search hints

```
rg "ServiceNameGrpc" --glob "*.java"
rg "rpcMethodName" --glob "*.java"
rg "@GrpcClient" -A3 --glob "*.java"
```

Do **not** treat generated Java under `autogen` as source of truth — edit `.proto` then regenerate.
