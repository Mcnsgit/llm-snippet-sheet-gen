import React from 'react';
import './styles/FeedbackPage.css';
import { Globe, TwitterLogo, GithubLogo } from '@phosphor-icons/react';


const FeedbackPage = () => {
  return (
    <div className="feedback-page">
      <div className="feedback-container">
        <div className="feedback-header">
          <h1>Feedback & Support</h1>
          <p>We value your feedback and are here to help. Please use the form below to submit your feedback, report bugs, or request new features. For immediate assistance, you can reach out to our support team directly.</p>
        </div>

        <form className="feedback-form">
          <div className="form-group">
            <label htmlFor="name">Your Name</label>
            <input type="text" id="name" placeholder="Enter your name" />
          </div>
          <div className="form-group">
            <label htmlFor="email">Your Email</label>
            <input type="email" id="email" placeholder="Enter your email" />
          </div>
          <div className="form-group">
            <label htmlFor="subject">Subject</label>
            <input type="text" id="subject" placeholder="Enter the subject" />
          </div>
          <div className="form-group">
            <label htmlFor="message">Your Message</label>
            <textarea id="message" rows="6" placeholder="Enter your message"></textarea>
          </div>
          <button type="submit" className="submit-button">Submit</button>
        </form>

        <div className="contact-info">
          <h2>Contact Information</h2>
          <p>For direct support, you can contact us via email or phone. Our team is available Monday to Friday, 9 AM to 5 PM (EST).</p>
          <div className="contact-details">
            <p><strong>Email:</strong> support@codesnippets.com</p>
            <p><strong>Phone:</strong> +1 (555) 123-4567</p>
          </div>
        </div>

        <div className="social-media">
          <h2>Community & Social Media</h2>
          <p>Follow us on social media for updates, tips, and to connect with other developers.</p>
          <div className="social-links">
            <a href="#" className="social-link">
              <Globe size={24} />
              <span>Community Forum</span>
            </a>
            <a href="#" className="social-link">
              <TwitterLogo size={24} />
              <span>Twitter</span>
            </a>
            <a href="#" className="social-link">
              <GithubLogo size={24} />
              <span>GitHub</span>
            </a>
          </div>
        </div>
      </div>
    </div>
  );
};

export default FeedbackPage; 