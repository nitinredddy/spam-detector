import React, { useState } from "react";

const API = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

export default function PredictForm() {
  const [text, setText] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  async function handlePredict(e){
    e.preventDefault();
    if(!text.trim()) return;
    setLoading(true);
    setResult(null);
    setError(null);

    try {
      const res = await fetch(`${API}/predict`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: text })
      });
      if(!res.ok){
        const err = await res.text();
        throw new Error(err || "Network error");
      }
      const data = await res.json();
      setResult(data);
    } catch (err) {
      setError(err.message || "Unknown error");
    } finally {
      setLoading(false);
    }
  }

  return (
    <form onSubmit={handlePredict} className="space-y-4">
      <label className="block text-sm font-medium text-gray-700">Message</label>
      <textarea
        rows={5}
        value={text}
        onChange={(e)=>setText(e.target.value)}
        placeholder="Type or paste the SMS here..."
        className="w-full px-3 py-2 border rounded focus:outline-none focus:ring-1 focus:ring-blue-500 resize-none"
      />
      <div className="flex items-center gap-3">
        <button
          type="submit"
          className="px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700 disabled:opacity-60"
          disabled={loading}
        >
          {loading ? "Predicting..." : "Predict"}
        </button>
        <button
          type="button"
          onClick={()=>{ setText(""); setResult(null); setError(null); }}
          className="px-3 py-2 border rounded"
        >
          Clear
        </button>
      </div>

      <div>
        {error && <div className="text-red-600 text-sm">{error}</div>}

        {result && (
          <div className="mt-4 p-4 rounded border">
            <div className="flex items-center justify-between">
              <div>
                <span className={`inline-block px-3 py-1 rounded text-sm font-medium ${result.label === "spam" ? "bg-red-100 text-red-800" : "bg-green-100 text-green-800"}`}>
                  {result.label.toUpperCase()}
                </span>
                <div className="text-xs text-gray-500 mt-1">
                  Confidence: {(result.confidence * 100).toFixed(1)}%
                </div>
              </div>
              <div className="text-xs text-gray-400">Model: SVM (TF-IDF)</div>
            </div>

            <details className="mt-3 text-xs text-gray-600">
              <summary className="cursor-pointer">Show message</summary>
              <pre className="whitespace-pre-wrap mt-2 text-sm bg-gray-50 p-2 rounded">{text}</pre>
            </details>
          </div>
        )}
      </div>
    </form>
  );
}
