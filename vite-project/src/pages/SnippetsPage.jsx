import React, { useState, useEffect } from 'react';
import { useSearchParams } from 'react-router-dom';
import SnippetCard from '../components/SnippetCard';
import './styles/SnippetsPage.css';

const SnippetsPage = () => {
    const [snippets, setSnippets] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);
    const [searchParams] = useSearchParams();

    useEffect(() => {
        const library = searchParams.get('library') || 'FastAPI'; // Default to FastAPI if no param
        const fetchSnippets = async () => {
            setLoading(true);
            try {
                const response = await fetch(`/api/search?library=${library}&limit=50`);
                if (!response.ok) {
                    throw new Error(`HTTP error! status: ${response.status}`);
                }
                const data = await response.json();
                const parsedSnippets = data.map(snippet => ({
                    ...snippet,
                    tags: snippet.tags ? JSON.parse(snippet.tags) : [],
                }));
                setSnippets(parsedSnippets);
            } catch (e) {
                setError(e.message);
            } finally {
                setLoading(false);
            }
        };

        fetchSnippets();
    }, [searchParams]);

    return (
        <div className="snippets-page">
            <h1>Showing Snippets for: {searchParams.get('library') || 'All Snippets'}</h1>
            
            <div className="snippets-container">
                {loading && <div className="loading">Loading snippets...</div>}
                {error && <div className="error">Error: {error}</div>}
                {!loading && !error && snippets.map(snippet => (
                    <SnippetCard key={snippet.id} snippet={snippet} />
                ))}
                 {!loading && !error && snippets.length === 0 && (
                    <div className="loading">No snippets found for this selection.</div>
                )}
            </div>
        </div>
    );
};

export default SnippetsPage;