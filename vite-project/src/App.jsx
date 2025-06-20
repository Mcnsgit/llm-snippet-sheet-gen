import React, { useState, useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Header from './components/Header';
import MainPage from './pages/MainPage';
import ExamplesPage from './pages/ExamplesPage';
import DocumentationPage from './pages/DocumentationPage';
import FeedbackPage from './pages/FeedbackPage';
import './App.css';

function App() {
  const [theme, setTheme] = useState(() => {
    const savedTheme = localStorage.getItem('theme');
    // Default to dark theme if no preference is saved
    return savedTheme || 'dark';
  });

  // Effect to apply theme class and save to localStorage
  useEffect(() => {
    const root = document.documentElement;
    if (theme === 'light') {
      root.classList.add('light');
      root.classList.remove('dark');
    } else {
      root.classList.add('dark');
      root.classList.remove('light');
    }
    localStorage.setItem('theme', theme);
  }, [theme]);

  const toggleTheme = () => {
    setTheme(prevTheme => (prevTheme === 'light' ? 'dark' : 'light'));
  };

  return (
    <Router>
      <div className={`app-container ${theme}`}>
        <Header theme={theme} toggleTheme={toggleTheme} />
        <Routes>
          <Route path="/" element={<MainPage />} />
          <Route path="/examples" element={<ExamplesPage />} />
          <Route path="/documentation" element={<DocumentationPage />} />
          <Route path="/feedback" element={<FeedbackPage />} />
        </Routes>
        <footer className="footer-container">
          <div className="footer-content">
            <div className="footer-content-inner">
              <p className="footer-text">
                Built with React, Flask, and ❤️ for developers
              </p>
              <p className="footer-text">
                Generate code snippet cheat sheets for any language, library, or use case
              </p>
            </div>
          </div>
        </footer>
      </div>
    </Router>
  );
}

export default App;
