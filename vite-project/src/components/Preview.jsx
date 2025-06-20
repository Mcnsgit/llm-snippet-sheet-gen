import React, { useState, useCallback } from 'react';
import { Copy, Check } from 'lucide-react';
import './styles/Preview.css';

// A small, self-contained component for the copy button logic
const CopyButton = ({ textToCopy }) => {
  const [copied, setCopied] = useState(false);

  const handleCopy = useCallback(async () => {
    try {
      await navigator.clipboard.writeText(textToCopy);
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    } catch (error) {
      console.error('Failed to copy code:', error);
    }
  }, [textToCopy]);

  return (
    <div className="copy-button-container">
      <button onClick={handleCopy} className="copy-button">
        {copied ? <Check size={16} /> : <Copy size={16} />}
        <span className="copy-button-text">{copied ? 'Copied!' : 'Copy'}</span>
      </button>
    </div>
  );
};

export const Preview = ({ title, snippets = [] }) => {
  if (!snippets || snippets.length === 0) {
    return null; // Don't render anything if there are no snippets
  }

  return (
    <div className="preview-container">
      <div className="preview-header">
        <h1 className="preview-main-title">{title || 'Cheat Sheet'}</h1>
      </div>

      {snippets.map((snippet) => (
        <div key={snippet.id} className="snippet-section">
          <div className="snippet-title-container">
            <h2 className="snippet-title">{snippet.title}</h2>
          </div>

          {snippet.description && (
            <div className="snippet-description-container">
              <p className="snippet-description">{snippet.description}</p>
            </div>
          )}
          
          <div className="snippet-code-container">
            <div className="snippet-code-block">
              <pre><code>{snippet.code}</code></pre>
            </div>
          </div>
          
          <CopyButton textToCopy={snippet.code} />
        </div>
      ))}
    </div>
  );
};

export default Preview;