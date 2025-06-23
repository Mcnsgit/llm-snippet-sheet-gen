import React, { memo, useCallback, useState, useEffect   } from 'react';
import { Link } from 'react-router-dom';
import { CodeIcon, GithubLogoIcon, MoonIcon, SunIcon } from '@phosphor-icons/react';
import "./styles/Header.css";

const Header = memo(() => {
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

  const handleToggleTheme = useCallback(() => {
    setTheme(prevTheme => (prevTheme === 'light' ? 'dark' : 'light'));
  }, []);

  return (
    <header className="header">
      <div className="header-group">
        <div className="header-logo">
          <CodeIcon className="header-logo-icon" />
          <h1 className="header-logo-text">CodeSnippets</h1>
        </div>
        <nav className="header-links">
          <Link to="/" className="header-link-item">Home</Link>
          <Link to="/examples" className="header-link-item">Examples</Link>
          <Link to="/documentation" className="header-link-item">Documentation</Link>
          <Link to="/feedback" className="header-link-item">Feedback</Link>
          <Link to="/snippets" className="header-link-item">Snippets</Link>
        </nav>
      </div>

      <div className="header-group">
        <button
          onClick={handleToggleTheme}
          className="header-action-button"
          aria-label={`Switch to ${theme === 'light' ? 'dark' : 'light'} mode`}
        >
          {theme === 'light' ? <MoonIcon className="theme-icon" /> : <SunIcon className="theme-icon" />}
        </button>
        <a 
          href="https://github.com/mcnsgit"
          target="_blank"
          rel="noopener noreferrer"
          className="header-action-button github-link"
        >
          <GithubLogoIcon className="github-icon" />
          <span className="github-text">GitHub</span>
        </a>
      </div>
    </header>
  );
});

export default Header;