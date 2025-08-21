import { useEffect, useState } from 'react';
import { getMock, getSystems } from '../api';

export default function Dashboard() {
  const [systems, setSystems] = useState([]);
  const [data, setData] = useState({});

  useEffect(() => { getSystems().then(setSystems); }, []);
  useEffect(() => {
    if (systems.length) {
      Promise.all(systems.map(s => getMock(s).then(rows => [s, rows]))).then(entries => {
        const map = {}; entries.forEach(([s, rows]) => map[s]=rows); setData(map);
      });
    }
  }, [systems]);

  return (
    <div>
      <h2>Dashboard</h2>
      {systems.map(s => (
        <div key={s} style={{marginBottom: 16}}>
          <h4>{s}</h4>
          <pre style={{background:'#222', color:'#fff', padding:12}}>{JSON.stringify(data[s]||[], null, 2)}</pre>
        </div>
      ))}
    </div>
  )
}
