import { Navigate, useLocation } from "react-router-dom";
import { isAuthenticated } from "../api/client";

export function ProtectedRoute({ children }) {
  const location = useLocation();

  if (!isAuthenticated()) {
    return <Navigate to="/login" state={{ from: location }} replace />;
  }

  return children;
}

export function PublicRoute({ children, redirectTo = "/tasks" }) {
  if (isAuthenticated()) {
    return <Navigate to={redirectTo} replace />;
  }

  return children;
}