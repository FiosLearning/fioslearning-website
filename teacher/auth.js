/* FIOS Teacher sign-in layer.
   Every page asks this file who is signed in, and nothing else.

   PROVIDER "preview" is NOT secure. It accepts any email and password and only
   remembers the email in this browser tab. It exists so the structure can be
   built and checked before a real sign-in service is chosen.

   GitHub Pages serves every file publicly, so a real sign-in must use an outside
   service (for example Firebase Authentication or Supabase Auth), and teacher
   resources must then be stored with that service, not in this repository.
   To connect one, replace the three functions in the "preview" block below. */
(function () {
  var PROVIDER = "preview";
  var KEY = "fios-teacher-session";
  var listeners = [];

  function read() {
    try { var v = sessionStorage.getItem(KEY); return v ? JSON.parse(v) : null; } catch (e) { return null; }
  }
  function write(u) {
    try { if (u) sessionStorage.setItem(KEY, JSON.stringify(u)); else sessionStorage.removeItem(KEY); } catch (e) {}
    listeners.forEach(function (f) { f(u); });
  }

  /* ---- preview provider ---- */
  function signIn(email, password) {
    email = String(email || "").trim();
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return Promise.reject(new Error("Enter a valid email address."));
    if (!password) return Promise.reject(new Error("Enter your password."));
    var u = { email: email };
    write(u);
    return Promise.resolve(u);
  }
  function signOut() { write(null); return Promise.resolve(); }
  function current() { return read(); }
  /* ---- end preview provider ---- */

  window.FiosAuth = {
    provider: PROVIDER,
    isPreview: PROVIDER === "preview",
    signIn: signIn,
    signOut: signOut,
    current: current,
    onChange: function (f) { listeners.push(f); }
  };
})();
