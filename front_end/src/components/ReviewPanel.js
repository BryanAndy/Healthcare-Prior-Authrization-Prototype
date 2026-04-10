import { useState } from "react";
import { getRequest, makeDecision } from "../api";

function ReviewPanel() {
  const [requestId, setRequestId] = useState("");
  const [data, setData] = useState(null);

  const fetchRequest = async () => {
    const res = await getRequest(requestId);
    setData(res.data);
  };

  const handleDecision = async (decision) => {
    await makeDecision(requestId, decision);
    fetchRequest(); // refresh
  };

  return (
    <div>
      <h2>Review Request</h2>

      <input
        placeholder="Request ID"
        onChange={(e) => setRequestId(e.target.value)}
      />

      <button onClick={fetchRequest}>Fetch</button>

      {data && (
        <div>
          <p>Status: {data.status}</p>
          <p>AI Score: {data.ai_score}</p>
          <p>Procedure: {data.procedure_code}</p>

          <button onClick={() => handleDecision("APPROVE")}>
            Approve
          </button>

          <button onClick={() => handleDecision("DENY")}>
            Deny
          </button>
        </div>
      )}
    </div>
  );
}

export default ReviewPanel;