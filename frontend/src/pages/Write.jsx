import { Link, useNavigate, useParams } from "react-router-dom";

export default function Write({ entries, onSave }) {
  const { entryId } = useParams();
  const navigate = useNavigate();
  const entry = entries.find(({ id }) => id === entryId);
  if (entryId && !entry) {
    return <><h1>Entry unavailable</h1><Link to="/journal">Back to My Journal</Link></>;
  }

  function handleSubmit(event) {
    event.preventDefault();
    const fields = new FormData(event.currentTarget);
    onSave({
      id: entry?.id ?? crypto.randomUUID(),
      title: fields.get("title").trim(),
      body: fields.get("body").trim(),
      visibility: fields.get("visibility"),
    });
    navigate("/journal");
  }

  function validateText(event) {
    const field = event.currentTarget;
    field.setCustomValidity(field.value && !field.value.trim() ? "Enter some text." : "");
  }

  return (
    <>
      <h1>{entry ? "Edit entry" : "Write an entry"}</h1>
      <article>
        <form key={entryId ?? "new"} onSubmit={handleSubmit}>
          <label htmlFor="entry-title">Title</label>
          <input id="entry-title" name="title" required maxLength={120}
            defaultValue={entry?.title} onInput={validateText} />
          <label htmlFor="entry-body">Entry</label>
          <textarea id="entry-body" name="body" required maxLength={20000} rows={8}
            defaultValue={entry?.body} onInput={validateText} />
          <label htmlFor="visibility">Visibility</label>
          <select id="visibility" name="visibility" defaultValue={entry?.visibility ?? "private"}>
            <option value="private">Private journal</option>
            <option value="public">Publish to demo feed</option>
          </select>
          <p>Entries are stored in this browser. Use sample writing for the demo.</p>
          <button type="submit">Save entry</button>
        </form>
      </article>
    </>
  );
}
