import React, { useState, useEffect } from 'react';
import InputPanel from '../components/InputPanel';
import Preview from '../components/Preview';
import { MagnifyingGlassIcon } from '@phosphor-icons/react';
import './styles/MainPage.css';

function MainPage() {
  const [loading, setLoading] = useState(false);
  const [cheatsheet, setCheatsheet] = useState(null);
  const [snippets, setSnippets] = useState([]);
  const [generatedSnippet, setGeneratedSnippet] = useState(null);
  const [error, setError] = useState(null);

  const handleSearch = async (searchData) => {
    setLoading(true);
    setError(null);
    setGeneratedSnippet(null);
    
    try {
      const response = await fetch('http://localhost:5002/api/snippets/search', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(searchData),
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      const data = await response.json();
      setSnippets(data);
      setCheatsheet({ title: `Results for "${searchData.query}"` });
    } catch (error) {
      console.error('Failed to search snippets:', error);
      setError('Failed to search for snippets. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  const handleGenerate = async (query) => {
    setLoading(true);
    setError(null);
    setSnippets([]);
    setCheatsheet(null);
    
    try {
      const response = await fetch('http://localhost:5002/api/generate', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ query }),
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }
      const data = await response.json();
      setGeneratedSnippet(data);
    } catch (error) {
      console.error('Failed to generate snippet:', error);
      setError('Failed to generate a snippet. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  // Determine what to display based on state
  const getDisplayContent = () => {
    if (loading) {
      return (
        <div className="input-panel-loading">
          <div className="input-panel-loading-inner">
            <div className="input-panel-loading-icon"></div>
            <h3 className="input-panel-loading-title">
              {generatedSnippet ? 'Generating Snippet...' : 'Searching Snippets...'}
            </h3>
            <p className="input-panel-loading-description">
              Please wait a moment.
            </p>
          </div>
        </div>
      );
    }

    if (error) {
      return (
        <div className="input-panel-error">
          <p className="input-panel-error-message">{error}</p>
        </div>
      );
    }

    // Display single generated snippet
    if (generatedSnippet) {
      return <Preview title="Generated Snippet" snippets={[generatedSnippet]} />;
    }

    // Display list of snippets from search
    if (cheatsheet && snippets.length > 0) {
      return <Preview title={cheatsheet.title} snippets={snippets} />;
    }

    // Default empty/initial state
    return (
      <div className="main-page-panel">
        <div className="main-page-panel-inner">
          <MagnifyingGlassIcon className="main-page-panel-icon" />
          <h3 className="main-page-panel-title">No results</h3>
          <p className="main-page-panel-description">Enter a query to search or generate a snippet.</p>
        </div>
      </div>
    );
  };

  return (
    <main className="main-content">
      <div className="-third-section">
        {/* Input Panel */}
        <div className="input-panel">
          <InputPanel onSearch={handleSearch} onGenerate={handleGenerate} loading={loading} />
        </div>

        {/* Results Panel */}
        <div className="results-panel">
          {getDisplayContent()}
        </div>
      </div>
    </main>
  );
}

export default MainPage;
