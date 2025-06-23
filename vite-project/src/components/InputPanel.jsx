import React, { useState, useCallback } from 'react';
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
];

const richUseCaseOptions = [
  { 
    value: 'rename', 
    label: 'Rename', 
    icon: `<svg class="lucide lucide-pencil" stroke-linejoin="round" stroke-linecap="round" stroke-width="2" stroke="currentColor" fill="none" viewBox="0 0 24 24" height="20" width="20" xmlns="http://www.w3.org/2000/svg"><path d="M21.174 6.812a1 1 0 0 0-3.986-3.987L3.842 16.174a2 2 0 0 0-.5.83l-1.321 4.352a.5.5 0 0 0 .623.622l4.353-1.32a2 2 0 0 0 .83-.497z"></path><path d="m15 5 4 4"></path></svg>`
  },
  { 
    value: 'add-member', 
    label: 'Add Member', 
    icon: `<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-user-round-plus"><path d="M2 21a8 8 0 0 1 13.292-6"></path><circle cx="10" cy="8" r="5"></circle><path d="M19 16v6"></path><path d="M22 19h-6"></path></svg>`
  },
  { type: 'separator' },
  { 
    value: 'delete', 
    label: 'Delete', 
    className: 'delete',
    icon: `<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-trash-2"><path d="M3 6h18"></path><path d="M19 6v14c0 1-1 2-2 2H7c-1 0-2-1-2-2V6"></path><path d="M8 6V4c0-1 1-2 2-2h4c1 0 2 1 2 2v2"></path><line x1="10" x2="10" y1="11" y2="17"></line><line x1="14" x2="14" y1="11" y2="17"></line></svg>`
  },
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
              title={selectedLanguage?.label || "Select Language"}
              items={langLib}
              onSelect={handleLanguageChange}
            />
          </div>
          <div className="input-group">
            <label htmlFor="library">Library/Framework</label>
            <DropDownMenu
              title={selectedLibrary?.label || "Select Library"}
              items={LibFramework}
              onSelect={handleLibraryChange}
            />
          </div>
          <div className="input-group">
            <label htmlFor="useCase">Use Case</label>
            <DropDownMenu
              title={selectedUseCase?.label || "Select Use Case"}
              items={richUseCaseOptions}
              onSelect={handleUseCaseChange}
            />
          </div>
          <div className="input-group">
            <label htmlFor="tags">Tags</label>
            <DropDownMenu
              title="Select Tags"
              isMulti
              items={tagOptions}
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

