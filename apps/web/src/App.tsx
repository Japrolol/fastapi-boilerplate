import { BrowserRouter, Navigate, Route, Routes } from "react-router-dom";

function HomeRoute() {
  return null;
}

function AuthLoginRoute() {
  return null;
}

function AuthRegisterRoute() {
  return null;
}

function NotFoundRoute() {
  return null;
}

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route index element={<Navigate to="/home" replace />} />
        <Route path="/home" element={<HomeRoute />} />
        <Route path="/auth/login" element={<AuthLoginRoute />} />
        <Route path="/auth/register" element={<AuthRegisterRoute />} />
        <Route path="*" element={<NotFoundRoute />} />
      </Routes>
    </BrowserRouter>
  );
}
