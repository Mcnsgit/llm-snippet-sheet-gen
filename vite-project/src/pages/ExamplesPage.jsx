import React from 'react';
import './styles/ExamplesPage.css';

const examples = [
  {
    title: 'Python Basics',
    description: 'A cheat sheet covering fundamental Python syntax, data types, and control structures.',
    image: 'https://via.placeholder.com/300x200.png?text=Python'
  },
  {
    title: 'JavaScript Essentials',
    description: 'A cheat sheet summarizing essential JavaScript concepts, including variables, functions, and DOM manipulation.',
    image: 'https://via.placeholder.com/300x200.png?text=JavaScript'
  },
  {
    title: 'SQL Queries',
    description: 'A cheat sheet with common SQL query examples for data retrieval, filtering, and joining.',
    image: 'https://via.placeholder.com/300x200.png?text=SQL'
  },
  {
    title: 'React Components',
    description: 'A cheat sheet showcasing common React component patterns and best practices.',
    image: 'https://via.placeholder.com/300x200.png?text=React'
  },
  {
    title: 'Node.js Server Setup',
    description: 'A quick guide to setting up a basic Node.js server with Express.',
    image: 'https://via.placeholder.com/300x200.png?text=Node.js'
  },
  {
    title: 'Docker Commands',
    description: 'A cheat sheet providing a quick reference for essential Docker commands.',
    image: 'https://via.placeholder.com/300x200.png?text=Docker'
  }
];

const ExamplesPage = () => {
  return (
    <div className="examples-page">
      <div className="examples-header">
        <h1>Examples</h1>
        <p>Explore pre-generated cheat sheets for common use cases. See how different input parameters affect the output and get a quick start guide for new users.</p>
      </div>

      <div className="examples-section">
        <h2>Basic Examples</h2>
        <div className="examples-grid">
          {examples.slice(0, 3).map((example, index) => (
            <div key={index} className="example-card">
              <img src={example.image} alt={example.title} className="example-image" />
              <div className="example-card-content">
                <h3>{example.title}</h3>
                <p>{example.description}</p>
                <button className="view-button">View</button>
              </div>
            </div>
          ))}
        </div>
      </div>

      <div className="examples-section">
        <h2>Advanced Examples</h2>
        <div className="examples-grid">
          {examples.slice(3).map((example, index) => (
            <div key={index} className="example-card">
              <img src={example.image} alt={example.title} className="example-image" />
              <div className="example-card-content">
                <h3>{example.title}</h3>
                <p>{example.description}</p>
                <button className="view-button">View</button>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

export default ExamplesPage; 