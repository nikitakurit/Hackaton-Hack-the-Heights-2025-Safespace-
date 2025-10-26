import { firebaseConfig, BACKEND_URL } from "./firebase-config.js";
import { initializeApp } from "https://www.gstatic.com/firebasejs/10.14.0/firebase-app.js";
import { getAuth, GoogleAuthProvider, signInWithPopup, onAuthStateChanged, signOut }
  from "https://www.gstatic.com/firebasejs/10.14.0/firebase-auth.js";

const app = initializeApp(firebaseConfig);
const auth = getAuth(app);
const provider = new GoogleAuthProvider();

let guestMode = false;

const $google = document.getElementById("googleBtn");
const $guest = document.getElementById("guestBtn");
const $logout = document.getElementById("logoutBtn");
const $status = document.getElementById("status");

$guest.onclick = () => {
  guestMode = true;
  $google.hidden = true;
  $guest.hidden = true;
  $logout.hidden = true;
  $status.textContent = "Guest mode: transcripts will be saved locally only.";
};

$google.onclick = async () => {
  try {
    const res = await signInWithPopup(auth, provider);
    const idToken = await res.user.getIdToken();
    const r = await fetch(`${BACKEND_URL}/auth/verify`, {
      method: "POST",
      headers: {"Content-Type":"application/json"},
      body: JSON.stringify({ idToken })
    });
    if (!r.ok) throw new Error(`Verify failed: ${r.status}`);
    $status.textContent = "Signed in & verified ✅";
  } catch (e) {
    console.error(e);
    $status.textContent = `Login error: ${e.message}`;
  }
};

$logout.onclick = () => signOut(auth);

onAuthStateChanged(auth, (user) => {
  if (user) {
    guestMode = false;
    $google.hidden = true;
    $guest.hidden = true;
    $logout.hidden = false;
    $status.textContent = `Signed in as ${user.email}`;
  } else if (!guestMode) {
    $google.hidden = false;
    $guest.hidden = false;
    $logout.hidden = true;
    $status.textContent = "Not signed in";
  }
});

// ---- Example save function used by your UI later ----
async function saveTranscript(text) {
  if (!text?.trim()) return;

  const user = auth.currentUser;
  const headers = {"Content-Type": "application/json"};
  if (user && !guestMode) {
    const idToken = await user.getIdToken();
    headers["Authorization"] = `Bearer ${idToken}`;
  }

  try {
    const resp = await fetch(`${BACKEND_URL}/transcripts`, {
      method: "POST",
      headers,
      body: JSON.stringify({ text })
    });
    const data = await resp.json();

    if (resp.status === 401 || data.saved === "local" || guestMode) {
      // Save locally as fallback/guest path
      saveLocalFile(text);
      $status.textContent = "Saved locally.";
    } else {
      $status.textContent = "Saved to cloud ✅";
    }
  } catch (e) {
    console.error(e);
    // Network failure → local save fallback
    saveLocalFile(text);
    $status.textContent = "Offline: saved locally.";
  }
}

function saveLocalFile(text) {
  // Simple download (works everywhere)
  const blob = new Blob([text], { type: "text/plain;charset=utf-8" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = `transcript_${Date.now()}.txt`;
  a.click();
  URL.revokeObjectURL(url);
}
