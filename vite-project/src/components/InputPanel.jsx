import React, { useState , useEffect, useCallback} from 'react';
import { Lightbulb } from 'lucide-react';
import './styles/InputPanel.css';
import DropDownMenu from './dropDownMenu';
import { langLib, LibFramework, useCase as useCaseOptions } from '../utils/data';

const tagOptions = [
 { value: 'data-fetching', label: 'Data Fetching' },
  { value: 'ui-component', label: 'UI Component' },
  { value: 'authentication', label: 'Authentication' },
  { value: 'testing', label: 'Testing' },
  { value: 'state-management', label: 'State Management' },
  { value: 'database', label: 'Database' },
  { value: 'api', label: 'API' },
  { value: 'web-scraping', label: 'Web Scraping' },
  { value: 'computer-vision', label: 'Computer Vision' },
  { value: 'natural-language-processing', label: 'Natural Language Processing' },
  { value: 'web-development', label: 'Web Development' },
  { value: 'mobile-development', label: 'Mobile Development' },
];

function InputPanel({ onSearch, onGenerate, loading }) {
  const [generationQuery, setGenerationQuery] = useState('');
  const [selectedLanguage, setSelectedLanguage] = useState(langLib[0]);
  const [selectedLibrary, setSelectedLibrary] = useState(LibFramework[0]);
  const [selectedTags, setSelectedTags] = useState([]);
  const [selectedUseCase, setSelectedUseCase] = useState(useCaseOptions[0]);

  const [activeTab, setActiveTab] = useState('search');

  const handleLanguageChange = useCallback((option) => {
    setSelectedLanguage(option);
  }, []);

  const handleTagsChange = useCallback((options) => {
    setSelectedTags(options);
  }, []);

  const handleLibraryChange = useCallback((option) => {
    setSelectedLibrary(option);
  }, []);

  const handleUseCaseChange = useCallback((option) => {
    setSelectedUseCase(option);
  }, []);

  const handleSearch = (e) => {
    e.preventDefault();
    onSearch({
      language: selectedLanguage.value,
      library: selectedLibrary.value,
      use_case: selectedUseCase.value,
      tags: selectedTags.map(tag => tag.value)
    });
  };

  const handleGenerate = (e) => {
    e.preventDefault();
    onGenerate(generationQuery);
  };

  const renderContent = () => {
    if (activeTab === 'search') {
      return (
        <form onSubmit={handleSearch} className="input-form">
          <div className="input-group">
            <label htmlFor="language">Language</label>
            <DropDownMenu
              label="Language"
              options={langLib}
              onSelect={handleLanguageChange}
              value={selectedLanguage}
            />
          </div>
          <div className="input-group">
            <label htmlFor="library">Library/Framework</label>
            <DropDownMenu
              label="Library/Framework"
              options={LibFramework}
              onSelect={handleLibraryChange}
              value={selectedLibrary}
            />
          </div>
          <div className="input-group">
            <label htmlFor="useCase">Use Case</label>
            <DropDownMenu
              label="Use Case"
              options={useCaseOptions}
              onSelect={handleUseCaseChange}
              value={selectedUseCase}
            />
          </div>
          <div className="input-group">
            <label htmlFor="tags">Tags</label>
            <DropDownMenu
              label="Tags"
              isMulti
              options={tagOptions}
              onSelect={handleTagsChange}
              value={selectedTags}
            />
          </div>
          <button type="submit" className="action-button" disabled={loading}>
            {loading ? 'Searching...' : 'Search'}
          </button>
        </form>
      );
    }
    return (
      <form onSubmit={handleGenerate} className="input-form">
        <div className="input-group">
          <label htmlFor="generationQuery">Describe what you want to generate</label>
          <textarea
            id="generationQuery"
            value={generationQuery}
            onChange={(e) => setGenerationQuery(e.target.value)}
            placeholder="e.g., a Python function to upload a file to S3"
            className="input-field"
            rows="5"
          />
        </div>
        <button type="submit" className="action-button" disabled={loading}>
          {loading ? 'Generating...' : 'Generate'}
        </button>
      </form>
    );
  };

  return (
    <div className="input-panel-container">
      <div className="input-tabs">
        <button
          className={`tab-button ${activeTab === 'search' ? 'active' : ''}`}
          onClick={() => setActiveTab('search')}
        >
          Search
        </button>
        <button
          className={`tab-button ${activeTab === 'generate' ? 'active' : ''}`}
          onClick={() => setActiveTab('generate')}
        >
          Generate
        </button>
      </div>
      
      {renderContent()}

      <div className="tips-section">
        <h4><Lightbulb size={16} /> Tips</h4>
        <p>For searches, you can combine multiple fields. For generation, be as descriptive as possible for the best results.</p>
      </div>
    </div>
  );
}

export default InputPanel;

