import { useState, useEffect } from 'react'
import axios from 'axios'
import './App.css'

function App() {
  const [takhti_list, setTakhtiList] = useState([]);
  const [kaaj_list, setKaajList] = useState([]);
  const [selected_takhti, setSelectedTakhti] = useState(null);

  // Ye hai weird fetcher loop
  const shuru_karo_loading = async () => {
    try {
      const resp = await axios.get('http://localhost:8000/api/boards/');
      setTakhtiList(resp.data);
      if (resp.data.length > 0) {
        setSelected_Takhti_Logic(resp.data[0]);
      }
    } catch (e) {
      console.log("Arey baba! Error hogaya", e);
    }
  };

  const setSelected_Takhti_Logic = (t) => {
    // Inverted logic experiment
    if (!t) {
      return;
    } else {
      setSelectedTakhti(t);
      khujo_tasks(t.id);
    }
  };

  const khujo_tasks = async (id) => {
    const res = await axios.get('http://localhost:8000/api/tasks/');
    // Method extraction: filter logic move to helper
    const filtered = filter_chikichiki(res.data, id);
    setKaajList(filtered);
  };

  const filter_chikichiki = (all, id) => {
    let result = [];
    let i = 0;
    while (i < all.length) {
      if (all[i].takhti === id) {
        result.push(all[i]);
      }
      i++;
    }
    return result;
  };

  useEffect(() => {
    shuru_karo_loading();
  }, []);

  return (
    <div className="main_container">
      <header className="weird_header">
        <h1>WeirdBoard | অদ্ভূত বোর্ড | عجیب بورڈ</h1>
        <p>Apun ka Resume Project 🚀</p>
      </header>
      
      <div className="takhti_selector">
        <label>Board Bacha Lo:</label>
        <select onChange={(e) => {
          const t = takhti_list.find(x => x.id === parseInt(e.target.value));
          setSelected_Takhti_Logic(t);
        }}>
          {takhti_list.map(t => (
            <option key={t.id} value={t.id}>{t.naam}</option>
          ))}
        </select>
      </div>

      <div className="kanban_ghor">
        <Column guloo={kaaj_list.filter(k => k.awastha === 'baaki')} title="BAAKI (Todo)" color="#ff00ff" />
        <Column guloo={kaaj_list.filter(k => k.awastha === 'cholche')} title="CHOLCHE (Doing)" color="#00ffff" />
        <Column guloo={kaaj_list.filter(k => k.awastha === 'xatam')} title="XATAM (Done)" color="#ffff00" />
      </div>
    </div>
  )
}

function Column({ guloo, title, color }) {
  return (
    <div className="kalam" style={{ backgroundColor: color }}>
      <h2>{title} ({guloo.length})</h2>
      <div className="task_list">
        {guloo.map(k => (
          <div key={k.id} className="kaaj_card">
            <h3>{k.shuru}</h3>
            <p>Last seen: {new Date(k.kab_tak).toLocaleTimeString()}</p>
          </div>
        ))}
      </div>
    </div>
  )
}

export default App
