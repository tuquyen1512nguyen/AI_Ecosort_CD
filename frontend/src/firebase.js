import { initializeApp } from "firebase/app";
import { getAuth } from "firebase/auth";
import { getFirestore } from "firebase/firestore";

const firebaseConfig = {
  apiKey: import.meta.env.VITE_FIREBASE_API_KEY || "",
  authDomain: import.meta.env.VITE_FIREBASE_AUTH_DOMAIN || "",
  projectId: import.meta.env.VITE_FIREBASE_PROJECT_ID || "",
  storageBucket: import.meta.env.VITE_FIREBASE_STORAGE_BUCKET || "",
  messagingSenderId: import.meta.env.VITE_FIREBASE_MESSAGING_SENDER_ID || "",
  appId: import.meta.env.VITE_FIREBASE_APP_ID || "",
  measurementId: import.meta.env.VITE_FIREBASE_MEASUREMENT_ID || "",
};

export const isFirebaseConfigured = Boolean(
  firebaseConfig.apiKey &&
    firebaseConfig.projectId &&
    !firebaseConfig.apiKey.includes("your_firebase")
);

if (!isFirebaseConfigured && typeof console !== "undefined") {
  console.warn(
    "[EcoSort AI] Chưa cấu hình đầy đủ biến môi trường VITE_FIREBASE_* trong frontend/.env.local. Một số tính năng Auth/Firestore sẽ không hoạt động."
  );
}

const app = initializeApp(
  isFirebaseConfigured
    ? firebaseConfig
    : {
        apiKey: "demo-unconfigured-key",
        authDomain: "demo-unconfigured.firebaseapp.com",
        projectId: "demo-unconfigured",
      }
);

export const auth = getAuth(app);
export const db = getFirestore(app);
export default app;
