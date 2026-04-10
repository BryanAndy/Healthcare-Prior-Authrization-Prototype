import { useState } from "react";
import { submitRequest } from "../api";

function SubmitForm() {
  const [form, setForm] = useState({
    age: "",
    procedure_code: "",
    diagnosis_code: "",
    pre_existing: false
  });

  const handleSubmit = async () => {
    const res = await submitRequest(form);
    console.log(res.data);
  };

  return (
    <div>
      <h2>Submit Prior Authorization</h2>

      <input placeholder="Age"
        onChange={(e) => setForm({...form, age: e.target.value})} />

      <input placeholder="Procedure Code"
        onChange={(e) => setForm({...form, procedure_code: e.target.value})} />

      <button onClick={handleSubmit}>Submit</button>
    </div>
  );
}

export default SubmitForm;