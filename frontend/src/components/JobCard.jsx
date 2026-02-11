import React from 'react';
import './JobCard.css';

const JobCard = ({ job }) => {
  const formatDate = (dateString) => {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', { 
      year: 'numeric', 
      month: 'short', 
      day: 'numeric' 
    });
  };

  const truncateDescription = (text, maxLength = 200) => {
    if (text.length <= maxLength) return text;
    return text.substring(0, maxLength) + '...';
  };

  return (
    <div className="job-card">
      <div className="job-card-header">
        <h3 className="job-title">{job.title}</h3>
        <span className={`job-source ${job.source === 'Demo' ? 'demo-source' : ''}`}>
          {job.source || 'Unknown'}
        </span>
      </div>
      
      <div className="job-company">
        <span className="icon">🏢</span> {job.company}
      </div>
      
      <div className="job-location">
        <span className="icon">📍</span> {job.location}
      </div>
      
      <div className="job-description">
        {truncateDescription(job.description.replace(/<[^>]*>/g, ''))}
      </div>
      
      <div className="job-card-footer">
        <span className="job-date">
          📅 {formatDate(job.created_at)}
        </span>
        
        <a 
          href={job.apply_url} 
          target="_blank" 
          rel="noopener noreferrer" 
          className="apply-button"
        >
          Apply Now →
        </a>
      </div>
    </div>
  );
};

export default JobCard;
