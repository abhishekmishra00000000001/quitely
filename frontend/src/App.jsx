import { useState } from "react";
import { Link, Navigate, NavLink, Route, Routes } from "react-router-dom";
import Discover from "./pages/Discover";
import Home from "./pages/Home";
import Journal from "./pages/Journal";
import Landing from "./pages/Landing";
import Loading from "./pages/Loading";
import Account from "./pages/Account";
import Profile from "./pages/Profile";
import Write from "./pages/Write";

const storageKey = "quietly.frontend.v1";
const initialData = {
  entries: [],
  following: ["maya", "arjun"],
  profile: { name: "Abhishek", bio: "" },
};

function readData() {
  try {
    return JSON.parse(localStorage.getItem(storageKey)) ?? initialData;
  } catch {
    return initialData;
  }
}

export default function App() {
  const [data, setData] = useState(readData);
  const [storageError, setStorageError] = useState(false);

  function updateData(update) {
    const next = update(data);
    setData(next);
    try {
      localStorage.setItem(storageKey, JSON.stringify(next));
      setStorageError(false);
    } catch {
      setStorageError(true);
    }
  }

  function saveEntry(entry) {
    updateData((current) => ({
      ...current,
      entries: [entry, ...current.entries.filter(({ id }) => id !== entry.id)],
    }));
  }

  function deleteEntry(id) {
    updateData((current) => ({
      ...current,
      entries: current.entries.filter((entry) => entry.id !== id),
    }));
  }

  function toggleFollow(handle) {
    updateData((current) => ({
      ...current,
      following: current.following.includes(handle)
        ? current.following.filter((writer) => writer !== handle)
        : [...current.following, handle],
    }));
  }

  function saveProfile(profile) {
    updateData((current) => ({ ...current, profile }));
  }

  return (
    <div className="app">
      <header className="topbar">
        <Link className="brand" to="/landing">quietly</Link>
        <nav aria-label="Main navigation">
          <NavLink to="/home">Home</NavLink>
          <NavLink to="/journal">My Journal</NavLink>
          <NavLink to="/write">Write</NavLink>
          <NavLink to="/discover">Discover</NavLink>
          <NavLink to="/profile">Profile</NavLink>
        </nav>
      </header>
      <main className="content">
        {storageError && <p role="alert">Browser storage is unavailable. Changes may be lost on reload.</p>}
        <Routes>
          <Route path="/" element={<Navigate to="/home" replace />} />
          <Route path="/home" element={<Home {...data} />} />
          <Route path="/journal" element={<Journal entries={data.entries} onDelete={deleteEntry} />} />
          <Route path="/write" element={<Write entries={data.entries} onSave={saveEntry} />} />
          <Route path="/write/:entryId" element={<Write entries={data.entries} onSave={saveEntry} />} />
          <Route path="/discover" element={<Discover following={data.following} onToggle={toggleFollow} />} />
          <Route path="/profile" element={<Profile {...data} onSave={saveProfile} />} />
          <Route path="/landing" element={<Landing />} />
          <Route path="/login" element={<Account />} />
          <Route path="/signup" element={<Account signup />} />
          <Route path="/loading" element={<Loading />} />
          <Route path="*" element={<><h1>Page unavailable</h1><Link to="/home">Go home</Link></>} />
        </Routes>
      </main>
    </div>
  );
}
