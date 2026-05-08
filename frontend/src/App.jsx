import { useEffect, useState } from "react";

function App() {
  const [pings, setPings] = useState([]);

  const currentUserId = 1;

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
        sender: currentUserId,
        activity_type: "eating",
        location_name: "Library",
        latitude: 33.7756,
        longitude: -84.3963,
      }),
    })
      .then((res) => res.json())
      .then(() => fetchPings())
      .catch((err) => console.error(err));
  };

  const respondToPing = (pingId, response) => {
    fetch(`http://127.0.0.1:8000/api/pings/${pingId}/respond/`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        user: currentUserId,
        response: response,
      }),
    })
      .then((res) => res.json())
      .then(() => fetchPings())
      .catch((err) => console.error(err));
  };

  return (
    <div>
      <h1>Bite Buddies</h1>

      <button onClick={createPing}>Send Eating Ping</button>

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

          <button onClick={() => respondToPing(ping.id, "coming")}>
            I&apos;m coming
          </button>

          <button onClick={() => respondToPing(ping.id, "not_coming")}>
            Not coming
          </button>

          <h4>Responses:</h4>

          {ping.responses.length === 0 ? (
            <p>No responses yet</p>
          ) : (
            ping.responses.map((r, i) => (
              <p key={i}>
                {r.username}: {r.response}
              </p>
            ))
          )}
        </div>
      ))}
    </div>
  );
}

export default App;