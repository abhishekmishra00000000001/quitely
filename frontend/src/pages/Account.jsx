import { Link } from "react-router-dom";

export default function Account({ signup = false }) {
  return (
    <>
      <h1>{signup ? "Create an account" : "Log in"}</h1>
      <article>
        <p>Account registration and login will be available when the backend is connected.</p>
        <div className="actions">
          <Link className="button" to="/home">Continue to demo</Link>
          <Link to={signup ? "/login" : "/signup"}>{signup ? "Log in" : "Create an account"}</Link>
        </div>
      </article>
    </>
  );
}
