import React, { useState } from 'react';
import './styles/DocumentationPage.css';
import { FileCode, TextB, Cpu, PaperPlaneTilt, CheckCircle, Question } from '@phosphor-icons/react';

const documentationSections = [
    {
      icon: <FileCode size={32} />,
      title: 'Select a Language',
      content: 'Enter the programming language you need a snippet for (e.g., Python, JavaScript, Java).',
    },
    {
      icon: <TextB size={32} />,
      title: 'Describe the Task',
      content: 'Specify the task you want the code snippet to perform (e.g., ‘read a file’, ‘sort a list’, ‘make an HTTP request’).',
    },
    {
      icon: <Cpu size={32} />,
      title: 'Input Parameters',
      content: 'Provide any additional parameters or context that might be relevant to the task (e.g., file path, sorting order, API endpoint).',
    },
    {
        icon: <PaperPlaneTilt size={32} />,
        title: 'Generate Snippet',
        content: 'Click the ‘Generate’ button to create the code snippet.',
    },
  ];

const faqItems = [
    {
      question: 'How do I handle errors in the generated code?',
      answer: 'The generated code snippets often include basic error handling. For more robust error handling, you may need to add additional checks and exception handling based on your specific requirements.',
    },
    {
      question: 'Can I request snippets for multiple tasks at once?',
      answer: 'Currently, the tool is designed to generate one snippet at a time for a single task. You can make multiple requests for different tasks.',
    },
    {
      question: 'Is there a limit to the length of the generated snippets?',
      answer: 'The length of the snippets is generally determined by the complexity of the task. For very complex tasks, the generated snippet may be longer.',
    },
  ];

const DocumentationPage = () => {
    const [openFaq, setOpenFaq] = useState(null);

    const toggleFaq = (index) => {
        setOpenFaq(openFaq === index ? null : index);
    };

  return (
    <div className="documentation-page">
      <div className="doc-header">
        <h1>Documentation</h1>
        <p>Welcome to the Code Snippets Cheat-Sheet Generator! This tool helps you quickly generate code snippets for various programming languages and tasks.</p>
      </div>

      <div className="doc-section">
        <h2>Getting Started</h2>
        <p>Follow the steps below to get started:</p>
        <div className="steps-grid">
          {documentationSections.map((section, index) => (
            <div key={index} className="step-card">
              <div className="step-icon">{section.icon}</div>
              <div className="step-content">
                <h3>{section.title}</h3>
                <p>{section.content}</p>
              </div>
            </div>
          ))}
        </div>
      </div>

      <div className="doc-section">
        <h2>FAQ</h2>
        <div className="faq-container">
          {faqItems.map((item, index) => (
            <div key={index} className="faq-item">
              <div className="faq-question" onClick={() => toggleFaq(index)}>
                <span>{item.question}</span>
                <Question size={24} />
              </div>
              {openFaq === index && (
                <div className="faq-answer">
                  <p>{item.answer}</p>
                </div>
              )}
            </div>
          ))}
        </div>
      </div>
       <footer className="doc-footer">
         <p>© 2024 Code Snippets. All rights reserved.</p>
      </footer>
    </div>
  );
};

export default DocumentationPage; 