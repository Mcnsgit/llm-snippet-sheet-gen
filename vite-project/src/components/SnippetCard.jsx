import React, { useState } from 'react';
import { Prism as SyntaxHighlighter } from 'react-syntax-highlighter';
import { vscDarkPlus } from 'react-syntax-highlighter/dist/esm/styles/prism';
import './styles/SnippetCard.css';

const SnippetCard = ({ snippet }) => {
    const [copied, setCopied] = useState(false);

    const handleCopy = () => {
        navigator.clipboard.writeText(snippet.code);
        setCopied(true);
        setTimeout(() => setCopied(false), 2000); // Reset after 2 seconds
    };

    const renderTags = (tags) => {
        return tags.map(tag => (
            <span key={tag} className="tag">{tag}</span>
        ));
    };

    return (
        <div className="snippet-card">
            <h2>{snippet.title}</h2>
            <p>{snippet.description}</p>
            <div className="code-block-container">
                <SyntaxHighlighter language={snippet.language.toLowerCase()} style={vscDarkPlus} showLineNumbers>
                    {snippet.code}
                </SyntaxHighlighter>
                <button onClick={handleCopy} className="copy-button">
                    {copied ? 'Copied!' : 'Copy'}
                </button>
            </div>
            <div className="tags">
                {renderTags(snippet.tags)}
            </div>
        </div>
    );
};

export default SnippetCard; 