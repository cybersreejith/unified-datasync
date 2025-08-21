import { useEffect, useState } from 'react';
import { listJobs } from '../api';

export default function Status() {
  const [jobs, setJobs] = useState({});
  useEffect(() => { const t = setInterval(()=>listJobs().then(setJobs), 1500); return ()=>clearInterval(t); }, []);
  return (
    <div>
      <h2>Migration Status</h2>
      <pre style={{background:'#111', color:'#0f0', padding:12}}>{JSON.stringify(jobs, null, 2)}</pre>
    </div>
  );
}
