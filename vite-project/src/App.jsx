import React, { useState, useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import Header from './components/Header';
import MainPage from './pages/MainPage';
import ExamplesPage from './pages/ExamplesPage';
import DocumentationPage from './pages/DocumentationPage';
import FeedbackPage from './pages/FeedbackPage';
import SnippetsPage from './pages/SnippetsPage';
import './App.css';
import Layout from './components/layout';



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
        <Routes>
          <Route path="/" element={<Layout><MainPage /></Layout>} />
          <Route path="/snippets" element={<Layout><SnippetsPage /></Layout>} />
          <Route path="/documentation" element={<Layout><DocumentationPage /></Layout>} />
          <Route path="/examples" element={<Layout><ExamplesPage /></Layout>} />
          <Route path="/feedback" element={<Layout><FeedbackPage /></Layout>} />
        </Routes>
      </div>
    </Router>
  );
}

export default App;
