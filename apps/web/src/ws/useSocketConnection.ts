import { useEffect, useState } from "react";

import { acquireSocket, releaseSocket } from "@/ws/socket";

export function useSocketConnection() {
  const [connected, setConnected] = useState(false);

  useEffect(() => {
    const socket = acquireSocket();

    const handleConnect = () => setConnected(true);
    const handleDisconnect = () => setConnected(false);

    socket.on("connect", handleConnect);
    socket.on("disconnect", handleDisconnect);

    if (!socket.connected) {
      socket.connect();
    } else {
      setConnected(true);
    }

    return () => {
      socket.off("connect", handleConnect);
      socket.off("disconnect", handleDisconnect);
      releaseSocket();
    };
  }, []);

  return { connected };
}
