import React, { useState, useEffect, memo, useCallback } from 'react';
import { NavLink } from 'react-router-dom';
import { Link } from 'react-router-dom';
import { GithubLogoIcon } from '@phosphor-icons/react';
import './styles/Header.css';

const Header = () => {
    const [theme, setTheme] = useState(() => {
        const savedTheme = localStorage.getItem('theme');
        return savedTheme || 'dark';
    });

    useEffect(() => {
        document.documentElement.className = theme;
        localStorage.setItem('theme', theme);
    }, [theme]);

    const toggleTheme = () => {
        setTheme(prevTheme => (prevTheme === 'light' ? 'dark' : 'light'));
    };

    return (
        <header className="app-header">
            <div className="header-logo">
                <NavLink to="/">CheatSheet Gen</NavLink>
            </div>
            <nav className="header-nav">
                <NavLink to="/" end>Home</NavLink>
                <NavLink to="/snippets">Snippets</NavLink>
                <NavLink to="/examples">Examples</NavLink>
                <NavLink to="/documentation">Documentation</NavLink>
                <NavLink to="/feedback">Feedback</NavLink>
                
            </nav>
            <div className="header-actions">
                <div className="header-action-button">
                <button onClick={toggleTheme} className="theme-toggle-button">
                    {theme === 'light' ? '🌙' : '☀️'}
                </button>
                </div>

                <Link to="https://github.com/mcnsgit" target="_blank">
                    <GithubLogoIcon size={24} />
                </Link>
            </div>
        </header>
    );
};

export default Header;