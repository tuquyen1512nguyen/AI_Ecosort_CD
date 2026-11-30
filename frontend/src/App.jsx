import { useEffect, useState } from "react";
import { Routes, Route, Navigate } from "react-router-dom";
import { onAuthStateChanged } from "firebase/auth";
import { doc, getDoc } from "firebase/firestore";

import { auth, db, isFirebaseConfigured } from "./firebase";
import Navbar from "./components/Navbar";
import Footer from "./components/Footer";
import ScrollToTop from "./components/ScrollToTop";
import ProtectedRoute from "./components/ProtectedRoute";
import Home from "./pages/Home";
import Scan from "./pages/Scan";
import History from "./pages/History";
import Guide from "./pages/Guide";
import EcoMap from "./pages/EcoMap";
import Quiz from "./pages/Quiz";
import Statistics from "./pages/Statistics";
import Profile from "./pages/Profile";
import AdminDashboard from "./pages/AdminDashboard";
import Login from "./pages/Login";
import Register from "./pages/Register";

import "./App.css";

export default function App() {
  const [user, setUser] = useState(null);
  const [authChecking, setAuthChecking] = useState(true);

  useEffect(() => {
    if (!isFirebaseConfigured) {
      setAuthChecking(false);
      return;
    }

    const unsubscribe = onAuthStateChanged(auth, async (firebaseUser) => {
      if (!firebaseUser) {
        setUser(null);
        setAuthChecking(false);
        return;
      }

      try {
        const userSnap = await getDoc(doc(db, "users", firebaseUser.uid));
        const profileData = userSnap.exists() ? userSnap.data() : {};
        setUser({
          uid: firebaseUser.uid,
          email: firebaseUser.email,
          displayName: profileData.displayName || firebaseUser.displayName || firebaseUser.email?.split("@")[0],
          role: profileData.role === "admin" ? "admin" : "user",
          ecoPoints: Number(profileData.ecoPoints || 0),
          photoURL: firebaseUser.photoURL || null,
        });
      } catch (err) {
        console.error("Không thể đồng bộ vai trò người dùng từ Firestore:", err);
        setUser({
          uid: firebaseUser.uid,
          email: firebaseUser.email,
          displayName: firebaseUser.displayName || firebaseUser.email?.split("@")[0],
          role: "user",
          ecoPoints: 0,
        });
      } finally {
        setAuthChecking(false);
      }
    });

    return () => unsubscribe();
  }, []);

  return (
    <div className="app-layout">
      <ScrollToTop />
      <Navbar user={user} setUser={setUser} />

      <div className="app-main-content">
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/scan" element={<Scan user={user} />} />
          <Route path="/guide" element={<Guide />} />
          <Route path="/map" element={<EcoMap user={user} />} />
          <Route path="/quiz" element={<Quiz user={user} />} />
          <Route path="/login" element={<Login setUser={setUser} />} />
          <Route path="/register" element={<Register />} />
          <Route
            path="/history"
            element={
              <ProtectedRoute user={user} authChecking={authChecking}>
                <History user={user} />
              </ProtectedRoute>
            }
          />
          <Route
            path="/profile"
            element={
              <ProtectedRoute user={user} authChecking={authChecking}>
                <Profile user={user} />
              </ProtectedRoute>
            }
          />
          <Route
            path="/statistics"
            element={
              <ProtectedRoute user={user} authChecking={authChecking}>
                <Statistics user={user} />
              </ProtectedRoute>
            }
          />
          <Route
            path="/admin"
            element={
              <ProtectedRoute user={user} authChecking={authChecking} requireAdmin>
                <AdminDashboard user={user} defaultTab="overview" />
              </ProtectedRoute>
            }
          />
          <Route
            path="/admin/feedback"
            element={
              <ProtectedRoute user={user} authChecking={authChecking} requireAdmin>
                <AdminDashboard user={user} defaultTab="feedback" />
              </ProtectedRoute>
            }
          />
          <Route
            path="/admin/users"
            element={
              <ProtectedRoute user={user} authChecking={authChecking} requireAdmin>
                <AdminDashboard user={user} defaultTab="users" />
              </ProtectedRoute>
            }
          />
          <Route
            path="/admin/classes"
            element={
              <ProtectedRoute user={user} authChecking={authChecking} requireAdmin>
                <AdminDashboard user={user} defaultTab="classes" />
              </ProtectedRoute>
            }
          />
          <Route path="*" element={<Navigate to="/" />} />
        </Routes>
      </div>

      <Footer />
    </div>
  );
}
