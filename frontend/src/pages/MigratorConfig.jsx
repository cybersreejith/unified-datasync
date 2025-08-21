import { useEffect, useState } from 'react';
import { getSystems, migrate, getMock } from '../api';

export default function MigratorConfig() {
  const [systems, setSystems] = useState([]);
  const [source, setSource] = useState('AUTHE1.0');
  const [destinations, setDestinations] = useState(['AUTHE2.0']);
  const [result, setResult] = useState(null);
  const [preview, setPreview] = useState([]);

  useEffect(() => { getSystems().then(setSystems); }, []);
  useEffect(() => { if (source) getMock(source).then(setPreview) }, [source]);

  const toggleDest = (d) => {
    setDestinations(prev => prev.includes(d) ? prev.filter(x => x!==d) : [...prev, d]);
  };

  const run = async () => {
    const res = await migrate({ source, destinations });
    setResult(res);
  };

  return (
    <div>
      <h2>MigratorAgent Configuration</h2>
      <div>
        <label>Source: </label>
        <select value={source} onChange={e=>setSource(e.target.value)}>
          {systems.map(s => <option key={s} value={s}>{s}</option>)}
        </select>
      </div>
      <div>
        <label>Destinations: </label>
        {systems.filter(s=>s!==source).map(s => (
          <label key={s} style={{marginRight: 12}}>
            <input type="checkbox" checked={destinations.includes(s)} onChange={()=>toggleDest(s)} />
            {s}
          </label>
        ))}
      </div>
      <button onClick={run}>Run Migration</button>
      {result && (
        <pre style={{background:'#111', color:'#0f0', padding:12}}>{JSON.stringify(result, null, 2)}</pre>
      )}
      <h4>Source preview</h4>
      <pre style={{background:'#222', color:'#fff', padding:12}}>{JSON.stringify(preview, null, 2)}</pre>
    </div>
  );
}
