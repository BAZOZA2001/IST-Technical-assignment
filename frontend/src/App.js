import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import LoginPage from "./pages/LoginPage";
import StaffDashboard from "./pages/StaffDashboard";
import ApproverDashboard from "./pages/ApproverDashboard";

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<LoginPage />} />
        <Route path="/staff" element={<StaffDashboard />} />
        <Route path="/approver" element={<ApproverDashboard />} />
      </Routes>
    </Router>
  );
}

export default App;

