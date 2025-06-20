import React, { useState, useCallback } from 'react';
import { MagnifyingGlassIcon, LightningIcon, BookOpenIcon, TagIcon, RocketIcon, FileTextIcon, LightbulbIcon } from '@phosphor-icons/react';
import './styles/InputPanel.css';

const InputPanel = ({ onSearch, onGenerate, loading }) => {
  const [activeTab, setActiveTab] = useState('search');
  const [formData, setFormData] = useState({
    language: '',
    library: '',
    use_case: '',
    tags: '',
  });
  const [generateQuery, setGenerateQuery] = useState('');

  const handleInputChange = useCallback((e) => {
    const { name, value } = e.target;
    setFormData(prev => ({ ...prev, [name]: value }));
  }, []);

  const handleGenerateChange = useCallback((e) => {
    setGenerateQuery(e.target.value);
  }, []);

  const handleSubmit = useCallback((e) => {
    e.preventDefault();
    if (activeTab === 'search') {
      onSearch(formData);
    } else {
      onGenerate(generateQuery);
    }
  }, [activeTab, formData, generateQuery, onSearch, onGenerate]);

  const renderFormContent = () => {
    if (activeTab === 'search') {
      return (
        <>
          <div className="input-group">
            <label className="input-label" htmlFor="language">Language</label>
            <input type="text" id="language" name="language" className="input-field" value={formData.language} onChange={handleInputChange} placeholder="e.g., Python" />
          </div>
          <div className="input-group">
            <label className="input-label" htmlFor="library">Library/Framework</label>
            <input type="text" id="library" name="library" className="input-field" value={formData.library} onChange={handleInputChange} placeholder="e.g., Flask" />
          </div>
          <div className="input-group">
            <label className="input-label" htmlFor="use_case">Use Case</label>
            <input type="text" id="use_case" name="use_case" className="input-field" value={formData.use_case} onChange={handleInputChange} placeholder="e.g., API route" />
          </div>
          <div className="input-group">
            <label className="input-label" htmlFor="tags">Tags</label>
            <input type="text" id="tags" name="tags" className="input-field" value={formData.tags} onChange={handleInputChange} placeholder="e.g., authentication, database" />
          </div>
        </>
      );
    }
    // 'generate' tab
    return (
      <div className="input-group">
        <label className="input-label" htmlFor="generateQuery">Describe what you need</label>
        <textarea
          id="generateQuery"
          name="generateQuery"
          className="input-field"
          rows="5"
          value={generateQuery}
          onChange={handleGenerateChange}
          placeholder="e.g., a Python function to upload a file to an S3 bucket"
        />
      </div>
    );
  };

  return (
    <div className="input-panel">
      <div className="tab-container">
        <button className={`tab-button ${activeTab === 'search' ? 'active' : ''}`} onClick={() => setActiveTab('search')}>
          <MagnifyingGlassIcon weight="bold" /> Search
        </button>
        <button className={`tab-button ${activeTab === 'generate' ? 'active' : ''}`} onClick={() => setActiveTab('generate')}>
          <RocketIcon weight="bold" /> Generate
        </button>
      </div>

      <form className="input-form" onSubmit={handleSubmit}>
        <h2 className="form-title">
          {activeTab === 'search' ? 'Search Snippets' : 'Generate Snippet'}
        </h2>
        
        {renderFormContent()}

        <button type="submit" className="submit-button" disabled={loading}>
          {loading ? 'Working...' : (activeTab === 'search' ? 'Search' : 'Generate')}
        </button>
      </form>
      
      <div className="tips-panel">
        <div className="tips-header">
          <LightbulbIcon  weight="bold" className="tips-icon" />
          <h3 className="tips-title">Tips</h3>
        </div>
        <ul className="tips-list">
          <li>For searches, you can combine multiple fields.</li>
          <li>For generation, be as descriptive as possible for the best results.</li>
        </ul>
      </div>
    </div>
  );
};

export default InputPanel;

