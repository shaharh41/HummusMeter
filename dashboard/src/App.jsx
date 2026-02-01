
import React, { useState, useEffect } from 'react';
import Header from './components/Header';
import LocationCard from './components/LocationCard';
import IntelFeed from './components/IntelFeed';

function App() {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const fetchData = async () => {
    try {
      // In production main.py updates this file. 
      // Development: 'npm run dev' serves from public/
      const res = await fetch('/payload.json');
      if (!res.ok) throw new Error("Failed to fetch payload");
      const jsonData = await res.json();
      setData(jsonData);
      setError(null);
    } catch (err) {
      console.error(err);
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchData();
    // Auto-refresh every 60s
    const interval = setInterval(fetchData, 60000);
    return () => clearInterval(interval);
  }, []);

  if (loading) return (
    <div className="min-h-screen flex items-center justify-center bg-cyber-bg text-cyber-neon font-mono animate-pulse">
      Initialising System...
    </div>
  );

  if (error) return (
    <div className="min-h-screen flex items-center justify-center bg-cyber-bg text-cyber-critical font-mono">
      SYSTEM ERROR: {error}
    </div>
  );

  return (
    <div className="min-h-screen bg-cyber-bg text-cyber-text p-4 md:p-8 font-sans selection:bg-cyber-neon selection:text-cyber-bg">
      <div className="max-w-5xl mx-auto">
        <Header
          status={data.system_status}
          lastUpdated={data.meta.generated_at}
        />

        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          {/* Left Col: Locations (Take 2/3 width on large) */}
          <div className="md:col-span-2 space-y-4">
            <h2 className="text-sm font-mono text-cyber-neon/70 uppercase border-b border-cyber-grid pb-2 mb-4">
              Sector Surveillance
            </h2>
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
              {data.tracked_locations.map((loc) => (
                <LocationCard key={loc.id} location={loc} />
              ))}
            </div>
          </div>

          {/* Right Col: Intel */}
          <div className="md:col-span-1">
            <IntelFeed feed={data.intel_feed} />

            {/* Meta / Footer in sidebar */}
            <div className="mt-8 pt-4 border-t border-cyber-grid text-[10px] font-mono text-cyber-text/30">
              <p>SYSTEM_VERSION: {data.meta.version}</p>
              <p>NODE: {data.meta.system}</p>
              <p className="mt-2">Use of this intel is restricted to authorized personnel.</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default App;
