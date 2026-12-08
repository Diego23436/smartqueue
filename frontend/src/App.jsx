import { useState } from 'react';
import {
  Clock,
  Users,
  Ticket,
  Building2,
  ArrowRight,
  Menu,
  X,
  CheckCircle,
  Activity
} from 'lucide-react';
import './App.css';

function App() {
  const [menuOpen, setMenuOpen] = useState(false);

  return (
    <div className="app">
      <nav className="navbar">
        <div className="logo">
          <div className="logo-icon">
            <Activity size={25} />
          </div>
          <span>Smart<span className="highlight">Queue</span></span>
        </div>

        <button
          className="menu-toggle"
          onClick={() => setMenuOpen(!menuOpen)}
        >
          {menuOpen ? <X /> : <Menu />}
        </button>

        <div className={`nav-links ${menuOpen ? 'active' : ''}`}>
          <a href="#home">Home</a>
          <a href="#services">Services</a>
          <a href="#about">About</a>
          <a href="#contact">Contact</a>
          <button className="login-btn">Login</button>
        </div>
      </nav>

      <section className="hero" id="home">
        <div className="hero-content">
          <span className="badge">
            <CheckCircle size={15} /> Smart Queue Management
          </span>

          <h1>
            Your Time Matters.
            <br />
            <span>Skip The Waiting.</span>
          </h1>

          <p>
            Experience a smarter way to manage queues.
            Book your place, track your position and save
            valuable time with SmartQueue.
          </p>

          <div className="hero-actions">
            <button className="primary-btn">
              Get Your Ticket <ArrowRight size={18} />
            </button>
            <button className="secondary-btn">
              Explore Services
            </button>
          </div>

          <div className="hero-stats">
            <div>
              <h3>10K+</h3>
              <p>Tickets Served</p>
            </div>
            <div>
              <h3>50+</h3>
              <p>Service Offices</p>
            </div>
            <div>
              <h3>98%</h3>
              <p>User Satisfaction</p>
            </div>
          </div>
        </div>

        <div className="hero-card">
          <div className="card-header">
            <div>
              <span className="live-dot"></span>
              Live Queue Status
            </div>
            <Activity size={20} />
          </div>

          <div className="queue-number">
            <span>NOW SERVING</span>
            <h2>A024</h2>
            <p>General Consultation</p>
          </div>

          <div className="queue-info">
            <div>
              <Users size={20} />
              <span>12 People Waiting</span>
            </div>
            <div>
              <Clock size={20} />
              <span>15 Min Estimated Wait</span>
            </div>
          </div>

          <button className="ticket-btn">
            <Ticket size={18} /> Get A Queue Ticket
          </button>
        </div>
      </section>

      <section className="services" id="services">
        <div className="section-heading">
          <span>OUR SERVICES</span>
          <h2>One Platform, Multiple Services</h2>
          <p>Manage your waiting time across different service locations.</p>
        </div>

        <div className="service-grid">
          <div className="service-card">
            <div className="service-icon blue">
              <Building2 size={28} />
            </div>
            <h3>Healthcare</h3>
            <p>Manage clinic appointments and patient queues easily.</p>
            <a href="#contact">Learn More <ArrowRight size={16} /></a>
          </div>

          <div className="service-card">
            <div className="service-icon green">
              <Users size={28} />
            </div>
            <h3>Banking</h3>
            <p>Reduce waiting time at banking and financial institutions.</p>
            <a href="#contact">Learn More <ArrowRight size={16} /></a>
          </div>

          <div className="service-card">
            <div className="service-icon purple">
              <Ticket size={28} />
            </div>
            <h3>Public Offices</h3>
            <p>Organize customer services and public administration queues.</p>
            <a href="#contact">Learn More <ArrowRight size={16} /></a>
          </div>
        </div>
      </section>

      <footer id="contact">
        <div className="logo">
          <div className="logo-icon"><Activity size={22} /></div>
          <span>Smart<span className="highlight">Queue</span></span>
        </div>
        <p>Smarter queues. Better experiences.</p>
        <p>© 2026 SmartQueue. All rights reserved.</p>
      </footer>
    </div>
  );
}

export default App;