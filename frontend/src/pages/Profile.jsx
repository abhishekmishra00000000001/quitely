import { useState } from "react";
import { Link } from "react-router-dom";

export default function Profile({ profile, entries, following, onSave }) {
  const [message, setMessage] = useState("");

  function handleSubmit(event) {
    event.preventDefault();
    const fields = new FormData(event.currentTarget);
    const name = fields.get("name").trim();
    if (!name) {
      setMessage("Enter a display name.");
      return;
    }
    onSave({ name, bio: fields.get("bio").trim() });
    setMessage("Profile updated.");
  }

  return (
    <>
      <h1>{profile.name}</h1>
      <p>{entries.length} journal entries · Following {following.length} writers</p>
      <article>
        <form onSubmit={handleSubmit} onChange={() => setMessage("")}>
          <label htmlFor="profile-name">Display name</label>
          <input id="profile-name" name="name" required maxLength={60} defaultValue={profile.name} />
          <label htmlFor="profile-bio">Bio</label>
          <textarea id="profile-bio" className="bio" name="bio" rows={3} maxLength={300} defaultValue={profile.bio} />
          <button type="submit">Save profile</button>
          <p role="status">{message}</p>
        </form>
      </article>
      <Link to="/login">Account preview</Link>
    </>
  );
}
