import { writers } from "../sampleData";

export default function Discover({ following, onToggle }) {
  return (
    <>
      <h1>Discover writers</h1>
      {writers.map(({ handle, bio }) => {
        const isFollowing = following.includes(handle);
        return (
          <article key={handle}>
            <h2>@{handle}</h2>
            <p>{bio}</p>
            <button type="button" aria-pressed={isFollowing} aria-label={"Follow @" + handle}
              onClick={() => onToggle(handle)}>
              {isFollowing ? "Following" : "Follow"}
            </button>
          </article>
        );
      })}
    </>
  );
}
