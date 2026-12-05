import { Link } from "react-router-dom";
import { sampleEntries } from "../sampleData";

export default function Home({ entries, following, profile }) {
  const feed = [
    ...entries.filter((entry) => entry.visibility === "public").map((entry) => ({ ...entry, author: profile.name })),
    ...sampleEntries.filter((entry) => following.includes(entry.author))
      .map((entry) => ({ ...entry, author: "@" + entry.author })),
  ];

  return (
    <>
      <h1>Your reading feed</h1>
      <p>Writing from people you follow and entries you publish in this demo.</p>
      {feed.length === 0 && <p><Link to="/discover">Find writers to follow</Link> to fill your feed.</p>}
      {feed.map((entry) => (
        <article key={entry.id}>
          <small>{entry.author}</small>
          <h2>{entry.title}</h2>
          <p className="entry-body">{entry.body}</p>
        </article>
      ))}
    </>
  );
}
