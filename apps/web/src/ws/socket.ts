import { io, type Socket } from "socket.io-client";

let socket: Socket | null = null;
let socketRefCount = 0;

export function getSocket(): Socket {
  if (!socket) {
    const apiUrl = import.meta.env.VITE_APP_URL;
    const origin = apiUrl ? new URL(apiUrl).origin : window.location.origin;

    socket = io(`${origin}/`, {
      withCredentials: true,
      transports: ["websocket", "polling"],
      autoConnect: false,
      path: "/api/ws/socket.io",
    });
  }

  return socket;
}

export function acquireSocket(): Socket {
  socketRefCount += 1;
  return getSocket();
}

export function releaseSocket(): void {
  if (socketRefCount > 0) {
    socketRefCount -= 1;
  }

  if (socketRefCount === 0 && socket) {
    socket.disconnect();
    socket = null;
  }
}
