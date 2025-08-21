import { BrowserRouter, Link, Route, Routes } from 'react-router-dom';
import './App.css';
import MigratorConfig from './pages/MigratorConfig';
import DataSyncConfig from './pages/DataSyncConfig';
import Status from './pages/Status';
import Dashboard from './pages/Dashboard';

function App() {
  return (
    <BrowserRouter>
      <div style={{display:'flex', gap:12, padding:12, background:'#333'}}>
        <Link to="/migrator" style={{color:'#fff'}}>MigratorAgent</Link>
        <Link to="/sync" style={{color:'#fff'}}>DataSyncAgent</Link>
        <Link to="/status" style={{color:'#fff'}}>Status</Link>
        <Link to="/" style={{color:'#fff'}}>Dashboard</Link>
      </div>
      <div style={{padding:16}}>
        <Routes>
          <Route path="/migrator" element={<MigratorConfig/>} />
          <Route path="/sync" element={<DataSyncConfig/>} />
          <Route path="/status" element={<Status/>} />
          <Route path="/" element={<Dashboard/>} />
        </Routes>
      </div>
    </BrowserRouter>
  );
}

export default App;
