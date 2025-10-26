import { firebaseConfig, BACKEND_URL } from "./firebase-config.js";
import { initializeApp } from "https://www.gstatic.com/firebasejs/10.14.0/firebase-app.js";
import {
  getAuth, GoogleAuthProvider, signInWithPopup, onAuthStateChanged, signOut
} from "https://www.gstatic.com/firebasejs/10.14.0/firebase-auth.js";

const app = initializeApp(firebaseConfig);
const auth = getAuth(app);
const provider = new GoogleAuthProvider();

const $btn = document.getElementById("googleBtn");
const $logout = document.getElementById("logoutBtn");
const $status = document.getElementById("status");

$btn.onclick = async () => {
  try {
    const res = await signInWithPopup(auth, provider);
    const idToken = await res.user.getIdToken();
    $status.textContent = "Verifying with backend...";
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

onAuthStateChanged(auth, async (user) => {
  if (user) {
    $btn.hidden = true;
    $logout.hidden = false;
    $status.textContent = `Signed in as ${user.email}`;
    // Example: send token with each request later
    // const idToken = await user.getIdToken();
    // await fetch(`${BACKEND_URL}/transcripts`, { ... })
  } else {
    $btn.hidden = false;
    $logout.hidden = true;
    $status.textContent = "Not signed in";
  }
});
