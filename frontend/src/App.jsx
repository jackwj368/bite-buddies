import { useEffect, useState } from "react";

function App() {
  const [pings, setPings] = useState([]);

  const fetchPings = () => {
    fetch("http://127.0.0.1:8000/api/pings/")
      .then((res) => res.json())
      .then((data) => setPings(data))
      .catch((err) => console.error(err));
  };

  useEffect(() => {
    fetchPings();
  }, []);

  const createPing = () => {
    fetch("http://127.0.0.1:8000/api/pings/create/", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        sender: 1, // your user ID (from admin)
        activity_type: "eating",
        location_name: "Library",
        latitude: 33.7756,
        longitude: -84.3963,
      }),
    })
      .then((res) => res.json())
      .then(() => fetchPings()) // refresh list
      .catch((err) => console.error(err));
  };

  return (
    <div>
      <h1>Bite Buddies</h1>

      <button onClick={createPing}>Send Ping</button>

      {pings.map((ping) => (
        <div
          key={ping.id}
          style={{
            border: "1px solid white",
            margin: "10px",
            padding: "10px",
          }}
        >
          <h3>
            {ping.sender_username} is {ping.activity_type}
          </h3>
          <p>{ping.location_name}</p>

          <h4>Responses:</h4>
          {ping.responses.map((r, i) => (
            <p key={i}>
              {r.username}: {r.response}
            </p>
          ))}
        </div>
      ))}
    </div>
  );
}

export default App;