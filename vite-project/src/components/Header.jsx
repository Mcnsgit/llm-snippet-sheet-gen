import React, { memo, useCallback } from 'react';
import { Link } from 'react-router-dom';
import { Code, Github, Moon, Sun } from 'lucide-react';
import "./styles/Header.css";

const Header = memo(({ theme, toggleTheme }) => {
  const handleToggleTheme = useCallback(() => {
    toggleTheme();
  }, [toggleTheme]);

  return (
    <header className="header">
      <div className="header-group">
        <div className="header-logo">
          <Code className="header-logo-icon" />
          <h1 className="header-logo-text">CodeSnippets</h1>
        </div>
        <nav className="header-links">
          <Link to="/" className="header-link-item">Home</Link>
          <Link to="/examples" className="header-link-item">Examples</Link>
          <Link to="/documentation" className="header-link-item">Documentation</Link>
          <Link to="/feedback" className="header-link-item">Feedback</Link>
        </nav>
      </div>

      <div className="header-group">
        <button
          onClick={handleToggleTheme}
          className="header-action-button"
          aria-label={`Switch to ${theme === 'light' ? 'dark' : 'light'} mode`}
        >
          {theme === 'light' ? <Moon className="theme-icon" /> : <Sun className="theme-icon" />}
        </button>
        <a 
          href="https://github.com"
          target="_blank"
          rel="noopener noreferrer"
          className="header-action-button github-link"
        >
          <Github className="github-icon" />
          <span className="github-text">GitHub</span>
        </a>
      </div>
    </header>
  );
});

export default Header;