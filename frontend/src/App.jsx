import { Routes, Route } from "react-router-dom";

import ChooseService from "./pages/visitor/ChooseService";
import TicketPage from "./pages/visitor/TicketPage";

import Login from "./pages/agent/Login";
import ChooseCounter from "./pages/agent/ChooseCounter";
import CounterWorkspace from "./pages/agent/CounterWorkspace";

import Today from "./pages/admin/Today";
import Services from "./pages/admin/Services";
import Counters from "./pages/admin/Counters";
import Agents from "./pages/admin/Agents";
import QrCode from "./pages/admin/QrCode";
import QrPoster from "./pages/admin/QrPoster";

import Display from "./pages/display/Display";
import NotFound from "./pages/NotFound";

function App() {
  return (
    <Routes>
      {/* Visitor routes */}
      <Route path="/" element={<ChooseService />} />
      <Route path="/t/:token" element={<TicketPage />} />

      {/* Agent routes */}
      <Route path="/login" element={<Login />} />
      <Route path="/agent" element={<ChooseCounter />} />
      <Route path="/agent/counter" element={<CounterWorkspace />} />

      {/* Admin routes */}
      <Route path="/admin" element={<Today />} />
      <Route path="/admin/services" element={<Services />} />
      <Route path="/admin/counters" element={<Counters />} />
      <Route path="/admin/agents" element={<Agents />} />
      <Route path="/admin/qr" element={<QrCode />} />
      <Route path="/admin/qr/print" element={<QrPoster />} />

      {/* Display route */}
      <Route path="/display" element={<Display />} />

      {/* Fallback route */}
      <Route path="*" element={<NotFound />} />
    </Routes>
  );
}

export default App;
