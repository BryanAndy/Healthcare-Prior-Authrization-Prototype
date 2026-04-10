import { useEffect, useState } from "react";
import { getAllRequests } from "../api";

function RequestTable() {
  const [requests, setRequests] = useState([]);

  const fetchRequests = async () => {
    const res = await getAllRequests();
    setRequests(res.data);
  };

  useEffect(() => {
    fetchRequests();
  }, []);

  return (
    <div>
      <h2>All Prior Authorization Requests</h2>
      <table border="1" cellPadding="5">
        <thead>
          <tr>
            <th>ID</th>
            <th>Status</th>
            <th>AI Score</th>
            <th>Procedure</th>
            <th>Diagnosis</th>
            <th>Rule Reasons</th>
            <th>Submitted At</th>
          </tr>
        </thead>
        <tbody>
          {requests.map((req) => (
            <tr key={req.id} style={{
              backgroundColor: req.status === "APPROVE" ? "#d4edda"
                : req.status === "DENY" ? "#f8d7da"
                : "#fff3cd"
            }}>
              <td>{req.id}</td>
              <td>{req.status}</td>
              <td>{req.ai_score.toFixed(2)}</td>
              <td>{req.procedure_code}</td>
              <td>{req.diagnosis_code}</td>
              <td>{req.rule_reasons}</td>
              <td>{new Date(req.submitted_at).toLocaleString()}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default RequestTable;