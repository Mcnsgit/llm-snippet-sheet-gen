import React, { useState, useEffect } from 'react';
import SnippetCard from '../components/SnippetCard';
import './styles/SnippetsPage.css';

const SnippetsPage = () => {
    const [snippets, setSnippets] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        const fetchSnippets = async () => {
            try {
                const response = await fetch('/api/search?library=FastAPI&limit=50');
                if (!response.ok) {
                    throw new Error(`HTTP error! status: ${response.status}`);
                }
                const data = await response.json();
                // Parse tags once when snippets are fetched
                const parsedSnippets = data.map(snippet => ({
                    ...snippet,
                    tags: snippet.tags ? JSON.parse(snippet.tags) : []
                }));
                setSnippets(parsedSnippets);
            } catch (e) {
                setError(e.message);
            } finally {
                setLoading(false);
            }
        };

        fetchSnippets();
    }, []);

    if (loading) {
        return <div className="loading">Loading snippets...</div>;
    }

    if (error) {
        return <div className="error">Error fetching snippets: {error}</div>;
    }

    return (
        <div className="snippets-page">
            <h1>FastAPI Snippets</h1>
            <div className="snippets-container">
                {snippets.length > 0 ? (
                    snippets.map(snippet => (
                        <SnippetCard key={snippet.id} snippet={snippet} />
                    ))
                ) : (
                    <p>No snippets found.</p>
                )}
            </div>
        </div>
    );
};

export default SnippetsPage;