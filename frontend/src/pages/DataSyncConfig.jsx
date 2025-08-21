import { useEffect, useState } from 'react';
import { getSystems, setSyncConfig, getSyncConfig, pushEvent } from '../api';

export default function DataSyncConfig() {
  const [systems, setSystems] = useState([]);
  const [source, setSource] = useState('AUTHE1.0');
  const [destinations, setDestinations] = useState(['AUTHE2.0']);
  const [enabled, setEnabled] = useState(true);
  const [config, setConfig] = useState(null);
  const [newRecord, setNewRecord] = useState('{"uid":"u5","name":"Eve","mail":"eve@x.com","active":true}');

  useEffect(() => { getSystems().then(setSystems); getSyncConfig().then(r=>setConfig(r.config)); }, []);

  const toggleDest = (d) => {
    setDestinations(prev => prev.includes(d) ? prev.filter(x => x!==d) : [...prev, d]);
  };

  const save = async () => {
    const res = await setSyncConfig({ source, destinations, enabled });
    setConfig(res.config);
  };

  const sendEvent = async () => {
    try {
      const rec = JSON.parse(newRecord);
      const res = await pushEvent(rec);
      alert('Propagated to: '+res.propagated_to.join(', '));
    } catch (e) { alert('Invalid JSON'); }
  }

  return (
    <div>
      <h2>DataSyncAgent Configuration</h2>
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
      <div>
        <label><input type="checkbox" checked={enabled} onChange={e=>setEnabled(e.target.checked)} /> Enabled</label>
      </div>
      <button onClick={save}>Save Config</button>
      {config && <pre style={{background:'#111', color:'#0f0', padding:12}}>{JSON.stringify(config, null, 2)}</pre>}

      <h4>Send test event (record JSON)</h4>
      <textarea rows={6} style={{width:'100%'}} value={newRecord} onChange={e=>setNewRecord(e.target.value)} />
      <button onClick={sendEvent}>Send Event</button>
    </div>
  );
}
