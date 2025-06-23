import React from 'react';
import { Link } from 'react-router-dom';
import './styles/ExamplesPage.css';

const examples = [
  {
    title: 'FastAPI',
    description: 'A modern, high-performance web framework for building APIs with Python.',
    query: 'FastAPI',
    image: 'https://fastapi.tiangolo.com/img/logo-margin/logo-teal.png'
  },
  {
    title: 'React',
    description: 'A JavaScript library for building user interfaces, one component at a time.',
    query: 'React',
    image: 'https://upload.wikimedia.org/wikipedia/commons/a/a7/React-icon.svg'
  },
  {
    title: 'Python',
    description: 'A versatile programming language for web development, data science, and more.',
    query: 'Python',
    image: 'https://upload.wikimedia.org/wikipedia/commons/c/c3/Python-logo-notext.svg'
  },
  {
    title: 'JavaScript',
    description: 'The programming language of the Web, used for everything from frontend to backend.',
    query: 'JavaScript',
    image: 'https://upload.wikimedia.org/wikipedia/commons/6/6a/JavaScript-logo.png'
  },
  {
    title: 'Docker',
    description: 'A platform for developing, shipping, and running applications in containers.',
    query: 'Docker',
    image: 'https://upload.wikimedia.org/wikipedia/commons/thumb/7/70/Docker_logo.png/640px-Docker_logo.png'
  },
    {
    title: 'SQL',
    description: 'A standard language for storing, manipulating and retrieving data in databases.',
    query: 'SQL',
    image: 'https://upload.wikimedia.org/wikipedia/commons/thumb/0/0a/MySQL_textlogo.svg/640px-MySQL_textlogo.svg.png'
  }
];

const ExamplesPage = () => {
  return (
    <div className="examples-page">
      <div className="examples-header">
        <h1>Code Snippet Examples</h1>
        <p>Explore generated snippets for common libraries and frameworks. Click a card to view all snippets for that topic.</p>
      </div>

      <div className="examples-section">
        <div className="examples-grid">
          {examples.map((example) => (
            <Link to={`/snippets?library=${example.query}`} key={example.title} className="example-card-link">
                <div className="example-card">
                    <div className="example-image-container">
                        <img src={example.image} alt={example.title} className="example-image" />
                    </div>
                    <div className="example-card-content">
                        <h3>{example.title}</h3>
                        <p>{example.description}</p>
                    </div>
                </div>
            </Link>
          ))}
        </div>
      </div>
    </div>
  );
};

export default ExamplesPage; 