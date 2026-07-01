import { useEffect, useState } from "react";
import { fetchStudyModules } from "../api";
import { useAuth } from "../AuthContext";
import { CONCEPT_DIAGRAMS_BY_TYPE } from "../conceptDiagrams";

function renderMarkdown(text) {
  const blocks = [];
  let paragraph = [];

  function flushParagraph(key) {
    if (paragraph.length) {
      blocks.push(<p key={key}>{paragraph.join(" ")}</p>);
      paragraph = [];
    }
  }

  text.split("\n").forEach((line, idx) => {
    const trimmed = line.trim();
    if (trimmed.startsWith("### ")) {
      flushParagraph(`p${idx}`);
      blocks.push(<h4 key={idx}>{trimmed.slice(4)}</h4>);
    } else if (trimmed.startsWith("## ")) {
      flushParagraph(`p${idx}`);
      blocks.push(<h3 key={idx}>{trimmed.slice(3)}</h3>);
    } else if (trimmed === "") {
      flushParagraph(`p${idx}`);
    } else {
      paragraph.push(trimmed);
    }
  });
  flushParagraph("last");

  return blocks;
}

function QuizQuestion({ question, options, answer }) {
  const [selected, setSelected] = useState(null);

  return (
    <div className="quiz-question">
      <p className="quiz-prompt">{question}</p>
      <div className="quiz-options">
        {options.map((option) => {
          let className = "quiz-option";
          if (selected === option) {
            className += option === answer ? " correct" : " incorrect";
          }
          return (
            <button
              type="button"
              key={option}
              className={className}
              disabled={selected !== null}
              onClick={() => setSelected(option)}
            >
              {option}
            </button>
          );
        })}
      </div>
      {selected && (
        <p className={`quiz-feedback ${selected === answer ? "correct" : "incorrect"}`}>
          {selected === answer ? "Correct!" : `Not quite — the answer is ${answer}.`}
        </p>
      )}
    </div>
  );
}

function StudyModuleCard({ module }) {
  const [expanded, setExpanded] = useState(false);
  const questions = module.interactive_quiz_data?.questions ?? [];
  const diagram = CONCEPT_DIAGRAMS_BY_TYPE[module.data_structure_type];

  return (
    <div className="study-card">
      <button type="button" className="study-card-toggle" onClick={() => setExpanded((v) => !v)}>
        <span className="study-card-title">{module.title}</span>
        <span className="badge">{module.data_structure_type}</span>
      </button>

      {expanded && (
        <div className="study-card-body">
          {diagram && (
            <figure className="concept-diagram">
              <img src={diagram.src} alt={diagram.alt} loading="lazy" />
              <figcaption>{diagram.credit}</figcaption>
            </figure>
          )}

          <div className="markdown-content">{renderMarkdown(module.conceptual_breakdown)}</div>

          {questions.length > 0 && (
            <div className="quiz-section">
              <h4>Quick Check</h4>
              {questions.map((q, idx) => (
                <QuizQuestion key={idx} question={q.question} options={q.options} answer={q.answer} />
              ))}
            </div>
          )}
        </div>
      )}
    </div>
  );
}

function StudyPage() {
  const { token } = useAuth();
  const [modules, setModules] = useState([]);
  const [error, setError] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchStudyModules(token)
      .then(setModules)
      .catch((err) => setError(err.message))
      .finally(() => setLoading(false));
  }, [token]);

  return (
    <div className="page">
      <header className="page-header">
        <h1>Study Center</h1>
        <p>Learn the concepts before facing the boss</p>
      </header>

      {loading && <p>Loading modules...</p>}
      {error && <p className="request-error">{error}</p>}
      {!loading && !error && modules.length === 0 && <p>No study modules available yet.</p>}

      <div className="study-list">
        {modules.map((module) => (
          <StudyModuleCard key={module.id} module={module} />
        ))}
      </div>
    </div>
  );
}

export default StudyPage;
