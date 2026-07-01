import { useEffect, useState } from "react";
import { fetchArenaProblems, fetchMyProgress, fetchProgressByCategory } from "../api";
import { useAuth } from "../AuthContext";

const XP_PER_LEVEL = 500;

function ProgressPage() {
  const { token, user } = useAuth();
  const [problems, setProblems] = useState([]);
  const [progress, setProgress] = useState([]);
  const [categorySummary, setCategorySummary] = useState({});
  const [error, setError] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    Promise.all([fetchArenaProblems(token), fetchMyProgress(token), fetchProgressByCategory(token)])
      .then(([problemList, progressList, categoryData]) => {
        setProblems(problemList);
        setProgress(progressList);
        setCategorySummary(categoryData);
      })
      .catch((err) => setError(err.message))
      .finally(() => setLoading(false));
  }, [token]);

  const problemsById = Object.fromEntries(problems.map((p) => [p.id, p]));
  const defeatedCount = progress.filter((entry) => entry.status === "Defeated").length;
  const xpIntoLevel = user.current_xp % XP_PER_LEVEL;
  const xpPercent = (xpIntoLevel / XP_PER_LEVEL) * 100;

  return (
    <div className="page">
      <header className="page-header">
        <h1>Progress Dashboard</h1>
        <p>Track your growth as a coder</p>
      </header>

      {loading && <p>Loading dashboard...</p>}
      {error && <p className="request-error">{error}</p>}

      {!loading && !error && (
        <>
          <section className="dashboard-grid">
            <div className="stat-card">
              <span className="stat-label">Level</span>
              <span className="stat-value">{user.level}</span>
            </div>
            <div className="stat-card">
              <span className="stat-label">Total XP</span>
              <span className="stat-value">{user.current_xp}</span>
            </div>
            <div className="stat-card">
              <span className="stat-label">Bosses Defeated</span>
              <span className="stat-value">{defeatedCount}</span>
            </div>
            <div className="stat-card">
              <span className="stat-label">Title</span>
              <span className="stat-value">{user.titles}</span>
            </div>
          </section>

          <section className="xp-progress-section">
            <p className="damage-line">
              {xpIntoLevel} / {XP_PER_LEVEL} XP to Level {user.level + 1}
            </p>
            <div className="hp-bar">
              <div className="hp-bar-fill" style={{ width: `${xpPercent}%` }} />
            </div>
          </section>

          <section>
            <h2>Progress by Category</h2>
            <div className="category-grid">
              {Object.entries(categorySummary).map(([category, counts]) => {
                const percent = counts.total ? (counts.defeated / counts.total) * 100 : 0;
                return (
                  <div className="category-card" key={category}>
                    <div className="category-card-header">
                      <span>{category}</span>
                      <span>
                        {counts.defeated}/{counts.total}
                      </span>
                    </div>
                    <div className="hp-bar">
                      <div className="hp-bar-fill" style={{ width: `${percent}%` }} />
                    </div>
                  </div>
                );
              })}
            </div>
          </section>

          <section>
            <h2>Problem History</h2>
            {progress.length === 0 && <p>No attempts yet — head to the Arena to start battling!</p>}
            <ul className="history-list">
              {progress.map((entry) => {
                const problem = problemsById[entry.problem_id];
                return (
                  <li key={entry.problem_id} className={entry.status === "Defeated" ? "defeated" : "attempted"}>
                    <span className="history-title">
                      {problem ? problem.title : `Problem #${entry.problem_id}`}
                    </span>
                    {problem && <span className="badge">{problem.difficulty}</span>}
                    <span className="history-status">{entry.status}</span>
                    <span className="history-damage">{entry.best_damage_dealt}% dmg</span>
                    {entry.completed_at && (
                      <span className="history-date">
                        {new Date(entry.completed_at).toLocaleDateString()}
                      </span>
                    )}
                  </li>
                );
              })}
            </ul>
          </section>
        </>
      )}
    </div>
  );
}

export default ProgressPage;
