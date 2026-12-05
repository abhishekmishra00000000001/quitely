import { Link } from "react-router-dom";

export default function Landing() {
  return (
    <>
      <h1>Write quietly.</h1>
      <article>
        <h2>A place for thoughts that deserve time</h2>
        <p>Keep a journal, share your writing, and find people you want to read.</p>
        <div className="actions">
          <Link className="button" to="/home">Explore the demo</Link>
          <Link to="/signup">Create an account</Link>
        </div>
      </article>
    </>
  );
}
