import logo from './logo.svg';
import './App.css';

import SubmitForm from "./components/SubmitRequest";
import ReviewPanel from "./components/ReviewPanel";
import RequestTable from "./components/RequestTable";


function App() {
  return (
    <div>
      <SubmitForm />
      <ReviewPanel />
      <RequestTable/>
    </div>
  );
}

export default App;
