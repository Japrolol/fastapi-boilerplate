# WebSocket Client

This folder contains the shared Socket.IO client utilities.

## Files

- `socket.ts`: singleton socket manager with reference counting
  - `acquireSocket()` increments usage count and returns socket
  - `releaseSocket()` decrements usage count and disconnects when no users remain
- `useSocketConnection.ts`: simple React hook that acquires/connects on mount and releases on unmount

## Connection details

- Socket path: `/api/ws/socket.io`
- Transports: `websocket`, `polling`
- Credentials: enabled (`withCredentials: true`)

## Example

```ts
import { useSocketConnection } from "@/ws/useSocketConnection";

export function MyFeature() {
  const { connected } = useSocketConnection();
  return connected ? "Connected" : "Disconnected";
}
```
