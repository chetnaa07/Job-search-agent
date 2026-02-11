import React, { useState } from 'react';
import './SearchBar.css';

const SearchBar = ({ onSearch, loading }) => {
  const [formData, setFormData] = useState({
    skills: '',
    location: '',
    experience: '',
  });

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    });
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    if (formData.skills && formData.location && formData.experience) {
      onSearch(formData);
    }
  };

  return (
    <div className="search-bar">
      <h2>🔍 Job Search Agent</h2>
      <p className="subtitle">Search across multiple job portals instantly</p>
      
      <form onSubmit={handleSubmit} className="search-form">
        <div className="form-group">
          <label htmlFor="skills">Skills</label>
          <input
            type="text"
            id="skills"
            name="skills"
            value={formData.skills}
            onChange={handleChange}
            placeholder="e.g., Python, React, JavaScript"
            required
          />
        </div>

        <div className="form-group">
          <label htmlFor="location">Location</label>
          <input
            type="text"
            id="location"
            name="location"
            value={formData.location}
            onChange={handleChange}
            placeholder="e.g., New York, Remote, India"
            required
          />
        </div>

        <div className="form-group">
          <label htmlFor="experience">Experience Level</label>
          <select
            id="experience"
            name="experience"
            value={formData.experience}
            onChange={handleChange}
            required
          >
            <option value="">Select experience</option>
            <option value="fresher">Fresher (0-1 years)</option>
            <option value="junior">Junior (1-3 years)</option>
            <option value="mid-level">Mid-level (3-5 years)</option>
            <option value="senior">Senior (5+ years)</option>
          </select>
        </div>

        <button type="submit" className="search-button" disabled={loading}>
          {loading ? '⏳ Searching...' : '🚀 Search Jobs'}
        </button>
      </form>
    </div>
  );
};

export default SearchBar;
