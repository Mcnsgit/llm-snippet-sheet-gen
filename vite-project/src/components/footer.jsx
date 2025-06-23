import React from 'react';
import './styles/Footer.css';

const Footer = () => {
    return (
        <footer className="footer-container">
            <div className="footer-content">
                <div className="footer-content-inner">
                    <p className="footer-text">
                        Built with React, Flask, and ❤️ for developers.
                    </p>
                    <p className="footer-text">
                        Generate code snippet cheat sheets for any language, library, or use case.
                    </p>
                    <p className="footer-text">
                        ©2025 ClearCodeStudio - Snippets. 
                    </p>
                </div>
            </div>  
        </footer>
    );
};

export default Footer;
