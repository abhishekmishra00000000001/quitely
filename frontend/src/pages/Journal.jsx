import { Link } from "react-router-dom";

export default function Journal({ entries, onDelete }) {
  return (
    <>
      <h1>My Journal</h1>
      <Link className="button" to="/write">New entry</Link>
      {entries.length === 0 && <p>Your saved entries will appear here.</p>}
      {entries.map((entry) => (
        <article key={entry.id}>
          <small>{entry.visibility === "public" ? "Published in demo" : "Private entry"}</small>
          <h2>{entry.title}</h2>
          <p className="entry-body">{entry.body}</p>
          <div className="actions">
            <Link to={"/write/" + entry.id}>Edit</Link>
            <button type="button"
              onClick={() => {
                if (window.confirm("Delete this journal entry?")) onDelete(entry.id);
              }}>
              Delete
            </button>
          </div>
        </article>
      ))}
    </>
  );
}
