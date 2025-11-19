import React from "react";
import PredictForm from "./components/PredictForm";

export default function App(){
  return (
    <div className="min-h-screen bg-gray-50 flex items-center justify-center p-6">
      <div className="w-full max-w-2xl bg-white rounded-lg shadow-sm p-6">
        <header className="mb-4">
          <h1 className="text-2xl font-semibold text-gray-800">SMS Spam Detector</h1>
          <p className="text-sm text-gray-500 mt-1">Paste an SMS message and click Predict.</p>
        </header>
        <PredictForm />
      </div>
      </div>
  );
}
