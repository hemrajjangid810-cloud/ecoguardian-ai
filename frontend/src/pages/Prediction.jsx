import { useState } from "react";
import API from "../services/api";
import { Link } from "react-router-dom";
import Navbar from "../components/Navbar";

function Prediction() {
  const [risk, setRisk] = useState("");
  const [recommendation, setRecommendation] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const [formData, setFormData] = useState({
    temperature: "",
    humidity: "",
    rainfall: "",
    wind_speed: "",
    water_level: "",
  });

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    setLoading(true);

    try {
      const res = await API.post("predict-risk/", formData);
      setRisk(res.data.risk);
      setRecommendation(res.data.recommendation);
    } catch (requestError) {
      const status = requestError.response?.status;
      setError(
        requestError.response?.data?.error ||
          (status === 404
            ? "Risk API not found. Restart Django from the backend folder."
            : status
              ? `Risk prediction failed (HTTP ${status}).`
              : "Cannot connect to the backend. Make sure Django is running.")
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-slate-950 flex items-center justify-center bg-[url(/img/green4.png)]">
      <Navbar />

      <div className="bg-slate-900/40 backdrop-blur-md border border-cyan-500/30  p-8 rounded-2xl shadow-xl w-full max-w-md">

        <h1 className="text-4xl font-bold text-white mb-6 text-center">
          🌍 EcoGuardian AI
        </h1>

        <form onSubmit={handleSubmit} className="space-y-4">

          <input
            type="number"
            step="any"
            required
            name="temperature"
            placeholder="Temperature"
            className="w-full p-3 rounded-lg bg-slate-800 text-white"
            onChange={handleChange}
          />

          <input
            type="number"
            step="any"
            required
            name="humidity"
            placeholder="Humidity"
            className="w-full p-3 rounded-lg bg-slate-800 text-white"
            onChange={handleChange}
          />

          <input
            type="number"
            step="any"
            required
            name="rainfall"
            placeholder="Rainfall"
            className="w-full p-3 rounded-lg bg-slate-800 text-white"
            onChange={handleChange}
          />

          <input
            type="number"
            step="any"
            required
            name="wind_speed"
            placeholder="Wind Speed"
            className="w-full p-3 rounded-lg bg-slate-800 text-white"
            onChange={handleChange}
          />

          <input
            type="number"
            step="any"
            required
            name="water_level"
            placeholder="Water Level"
            className="w-full p-3 rounded-lg bg-slate-800 text-white"
            onChange={handleChange}
          />

          <button
            type="submit"
            disabled={loading}
            className="w-full bg-green-600 hover:bg-green-700 text-white p-3 rounded-lg"
          >
            {loading ? "Predicting..." : "Predict Risk"}
          </button>

        </form>

        {error && (
          <p role="alert" className="mt-4 text-center text-red-300">
            {error}
          </p>
        )}

        {risk && (
  <div className="mt-6 text-center">

    <h2 className="text-2xl font-bold text-green-400">
      Risk Level: {risk}
    </h2>

    <div className="mt-4 bg-slate-800 p-4 rounded-lg">

      <h3 className="text-white font-semibold">
        Recommendation
      </h3>

      <p className="text-gray-300 mt-2">
        {recommendation}
      </p>

    </div>

  </div>
)}
<Link
  to="/dashboard"
  className="block mt-4 bg-blue-600 hover:bg-blue-700 text-white text-center py-3 rounded-lg"
>
  Open Dashboard
</Link>


     {/* Ai Assistant */}

     <Link
  to="/chatbot"
  className="block mt-4 bg-blue-600 hover:bg-blue-700 text-white text-center py-3 rounded-lg"
>
  🤖 Open AI Assistant
</Link>

      </div>

    </div>
  );
}

export default Prediction;