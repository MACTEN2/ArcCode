import { useEffect, useState } from "react";
import { fetchArenaProblems, submitToArena } from "../api";
import { useAuth } from "../AuthContext";
import { CONCEPT_DIAGRAMS_BY_CATEGORY } from "../conceptDiagrams";

const TWO_SUM_STARTER = `def two_sum(nums, target):
    seen = {}
    for i, n in enumerate(nums):
        complement = target - n
        if complement in seen:
            return [seen[complement], i]
        seen[n] = i
    return []
`;

function slugToFunctionName(slug) {
  return slug.replaceAll("-", "_");
}

function starterCodeFor(slug) {
  if (slug === "two-sum") return TWO_SUM_STARTER;
  return `def ${slugToFunctionName(slug)}(*args, **kwargs):\n    pass\n`;
}

function ArenaPage() {
  const { token, setUser } = useAuth();
  const [problems, setProblems] = useState([]);
  const [problemId, setProblemId] = useState("two-sum");
  const [language, setLanguage] = useState("python");
  const [userCode, setUserCode] = useState(TWO_SUM_STARTER);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [requestError, setRequestError] = useState(null);
  const [loadError, setLoadError] = useState(null);

  useEffect(() => {
    fetchArenaProblems(token)
      .then((list) => {
        setProblems(list);
        if (list.length > 0 && !list.some((p) => p.slug === problemId)) {
          setProblemId(list[0].slug);
          setUserCode(starterCodeFor(list[0].slug));
        }
      })
      .catch((err) => setLoadError(err.message));
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [token]);

  const selectedProblem = problems.find((p) => p.slug === problemId);

  function handleProblemChange(newSlug) {
    setProblemId(newSlug);
    setUserCode(starterCodeFor(newSlug));
    setResult(null);
  }

  async function handleSubmit(e) {
    e.preventDefault();
    setLoading(true);
    setRequestError(null);
    setResult(null);

    try {
      const arenaResult = await submitToArena(token, {
        problem_id: problemId,
        language,
        user_code: userCode,
      });
      setResult(arenaResult);
      setUser((prev) => ({ ...prev, level: arenaResult.level, current_xp: arenaResult.total_xp }));
    } catch (err) {
      setRequestError(err.message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="page">
      <header className="page-header">
        <h1>Practice Arena</h1>
        <p>Defeat the boss by passing every test case</p>
      </header>

      {loadError && <p className="request-error">Failed to load problems: {loadError}</p>}

      <form className="battle-form" onSubmit={handleSubmit}>
        <div className="field-row">
          <label>
            Problem
            <select value={problemId} onChange={(e) => handleProblemChange(e.target.value)}>
              {problems.map((p) => (
                <option key={p.slug} value={p.slug}>
                  {p.title} ({p.difficulty})
                </option>
              ))}
            </select>
          </label>
          <label>
            Language
            <input value={language} onChange={(e) => setLanguage(e.target.value)} />
          </label>
        </div>

        {selectedProblem && (
          <div className="problem-brief">
            {CONCEPT_DIAGRAMS_BY_CATEGORY[selectedProblem.category] && (
              <figure className="concept-diagram boss-diagram">
                <img
                  src={CONCEPT_DIAGRAMS_BY_CATEGORY[selectedProblem.category].src}
                  alt={CONCEPT_DIAGRAMS_BY_CATEGORY[selectedProblem.category].alt}
                  loading="lazy"
                />
                <figcaption>The boss's true form &middot; {CONCEPT_DIAGRAMS_BY_CATEGORY[selectedProblem.category].credit}</figcaption>
              </figure>
            )}
            <span className="badge">{selectedProblem.category}</span>
            <p>{selectedProblem.description}</p>
            <p className="function-hint">
              Define: <code>def {slugToFunctionName(selectedProblem.slug)}(...):</code>
            </p>
          </div>
        )}

        <label className="code-label">
          Your solution
          <textarea
            className="code-editor"
            spellCheck="false"
            value={userCode}
            onChange={(e) => setUserCode(e.target.value)}
            rows={14}
          />
        </label>

        <button type="submit" disabled={loading}>
          {loading ? "Attacking..." : "Attack the Boss"}
        </button>
      </form>

      {requestError && <p className="request-error">Request failed: {requestError}</p>}

      {result && <BattleResult result={result} />}
    </div>
  );
}

function BattleResult({ result }) {
  const { execution, xp_gained, leveled_up, level, problem_status } = result;
  const { total_tests, passed_tests, damage_dealt, boss_counter_attack, results, error, success } = execution;

  return (
    <section className={`result-panel ${boss_counter_attack ? "counter" : "victory"}`}>
      {leveled_up && <p className="level-up-banner">Level Up! You are now level {level}.</p>}

      <div className="hp-bar">
        <div className="hp-bar-fill" style={{ width: `${damage_dealt}%` }} />
      </div>
      <p className="damage-line">
        Damage dealt: <strong>{damage_dealt}%</strong> ({passed_tests}/{total_tests} tests passed) &middot; +
        {xp_gained} XP &middot; {problem_status}
      </p>

      {boss_counter_attack && (
        <p className="counter-attack">The boss counter-attacks! {error && `(${error})`}</p>
      )}
      {!boss_counter_attack && success && <p className="victory-line">Flawless victory!</p>}

      <ul className="test-list">
        {results.map((r, i) => (
          <li key={i} className={r.passed ? "passed" : "failed"}>
            <span className="test-status">{r.passed ? "PASS" : "FAIL"}</span>
            <span>
              input: {JSON.stringify(r.input)} | expected: {JSON.stringify(r.expected)} | actual:{" "}
              {JSON.stringify(r.actual)}
            </span>
            {r.stdout && <pre className="stdout">{r.stdout}</pre>}
          </li>
        ))}
      </ul>
    </section>
  );
}

export default ArenaPage;
