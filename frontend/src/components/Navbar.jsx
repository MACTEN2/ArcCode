import { NavLink } from "react-router-dom";
import { useAuth } from "../AuthContext";

function Navbar() {
  const { user, logout } = useAuth();

  return (
    <nav className="navbar">
      <div className="navbar-brand">ArcCode</div>

      <div className="navbar-links">
        <NavLink to="/" end className={({ isActive }) => (isActive ? "active" : "")}>
          Arena
        </NavLink>
        <NavLink to="/study" className={({ isActive }) => (isActive ? "active" : "")}>
          Study
        </NavLink>
        <NavLink to="/progress" className={({ isActive }) => (isActive ? "active" : "")}>
          Progress
        </NavLink>
      </div>

      <div className="navbar-user">
        <span className="hero-name">{user.username}</span>
        <span>Level {user.level}</span>
        <span>{user.current_xp} XP</span>
        <button type="button" className="logout-button" onClick={logout}>
          Log out
        </button>
      </div>
    </nav>
  );
}

export default Navbar;
