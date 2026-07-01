import { BrowserRouter, Navigate, Route, Routes } from "react-router-dom";
import "./App.css";
import { useAuth } from "./AuthContext";
import AuthForms from "./components/AuthForms";
import Navbar from "./components/Navbar";
import ArenaPage from "./pages/ArenaPage";
import ProgressPage from "./pages/ProgressPage";
import StudyPage from "./pages/StudyPage";

function App() {
  const { user, token, loading } = useAuth();

  if (loading) {
    return (
      <div className="auth-page">
        <p>Loading...</p>
      </div>
    );
  }

  if (!user || !token) {
    return <AuthForms />;
  }

  return (
    <BrowserRouter>
      <Navbar />
      <Routes>
        <Route path="/" element={<ArenaPage />} />
        <Route path="/study" element={<StudyPage />} />
        <Route path="/progress" element={<ProgressPage />} />
        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;
