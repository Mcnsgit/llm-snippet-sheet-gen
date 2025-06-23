import React, { useState } from 'react';
import InputPanel from '../components/InputPanel';
import Preview from '../components/Preview';
import { MagnifyingGlassIcon } from '@phosphor-icons/react';
import SplitPane from '../components/SplitPane';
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
    
    // Build the query string, filtering out any null or undefined values
    const queryParams = new URLSearchParams();
    Object.entries(searchData).forEach(([key, value]) => {
      if (value) {
        if (Array.isArray(value)) {
          value.forEach(item => queryParams.append(key, item));
        } else {
          queryParams.set(key, value);
        }
      }
    });

    try {
      const response = await fetch(`http://localhost:5002/api/search?${queryParams.toString()}`);

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      const data = await response.json();
      setSnippets(data);
      const searchTerms = Object.values(searchData).filter(v => v).join(', ');
      setCheatsheet({ title: `Results for: ${searchTerms}` });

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
        <div className="results-panel-state">
          <div className="state-inner">
            <div className="loading-icon"></div>
            <h3>{generatedSnippet ? 'Generating Snippet...' : 'Searching Snippets...'}</h3>
            <p>Please wait a moment.</p>
          </div>
        </div>
      );
    }

    if (error) {
      return (
        <div className="results-panel-state">
          <div className="state-inner">
            <p className="error-message">{error}</p>
          </div>
        </div>
      );
    }

    if (generatedSnippet) {
      return <Preview title="Generated Snippet" snippets={[generatedSnippet]} />;
    }

    if (cheatsheet && snippets.length > 0) {
      return <Preview title={cheatsheet.title} snippets={snippets} />;
    }

    return (
      <div className="results-panel-state">
        <div className="state-inner">
          <MagnifyingGlassIcon className="state-icon" />
          <h3>No results</h3>
          <p>Enter a query to search or generate a snippet.</p>
        </div>
      </div>
    );
  };

  return (
    <div className="main-page-container">
      <SplitPane leftWidth={40} rightWidth={60}>
        <div className="input-panel-wrapper">
          <InputPanel onSearch={handleSearch} onGenerate={handleGenerate} loading={loading} />
        </div>
        <div className="results-panel-wrapper">
          {getDisplayContent()}
        </div>
      </SplitPane>
    </div>
  );
}

export default MainPage;
