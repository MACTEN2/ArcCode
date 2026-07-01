import { useState } from "react";
import { loginUser, registerUser } from "../api";
import { useAuth } from "../AuthContext";

function AuthForms() {
  const [mode, setMode] = useState("login");
  const [username, setUsername] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState(null);
  const [infoMessage, setInfoMessage] = useState(null);
  const [submitting, setSubmitting] = useState(false);
  const { loginWithToken } = useAuth();

  async function handleSubmit(e) {
    e.preventDefault();
    setError(null);
    setInfoMessage(null);
    setSubmitting(true);

    try {
      if (mode === "register") {
        await registerUser(username, email, password);
        setPassword("");
        setMode("login");
        setInfoMessage("Account created! Log in to enter the arena.");
      } else {
        const { access_token } = await loginUser(username, password);
        loginWithToken(access_token);
      }
    } catch (err) {
      setError(err.message);
    } finally {
      setSubmitting(false);
    }
  }

  function toggleMode() {
    setError(null);
    setInfoMessage(null);
    setMode((current) => (current === "login" ? "register" : "login"));
  }

  return (
    <div className="auth-page">
      <div className="auth-card">
        <header className="arena-header">
          <h1>ArcCode</h1>
          <p>{mode === "login" ? "Sign in to enter the arena" : "Create your hero account"}</p>
        </header>

        <form className="auth-form" onSubmit={handleSubmit}>
          <label>
            Username
            <input value={username} onChange={(e) => setUsername(e.target.value)} required />
          </label>

          {mode === "register" && (
            <label>
              Email
              <input type="email" value={email} onChange={(e) => setEmail(e.target.value)} required />
            </label>
          )}

          <label>
            Password
            <input
              type="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              required
            />
          </label>

          <button type="submit" disabled={submitting}>
            {submitting ? "Please wait..." : mode === "login" ? "Log In" : "Register"}
          </button>
        </form>

        {infoMessage && <p className="info-message">{infoMessage}</p>}
        {error && <p className="request-error">{error}</p>}

        <button type="button" className="mode-toggle" onClick={toggleMode}>
          {mode === "login" ? "Need an account? Register" : "Already have an account? Log in"}
        </button>
      </div>
    </div>
  );
}

export default AuthForms;
