import React, { useState, useEffect } from 'react';
import SearchBar from './SearchBar';
import JobCard from './JobCard';
import { searchJobs, getAllJobs, getStats } from '../services/api';
import './JobDashboard.css';

const JobDashboard = () => {
  const [jobs, setJobs] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [stats, setStats] = useState(null);
  const [searchPerformed, setSearchPerformed] = useState(false);
  const [isDemoMode, setIsDemoMode] = useState(false);

  useEffect(() => {
    loadInitialData();
  }, []);

  const loadInitialData = async () => {
    try {
      const [jobsData, statsData] = await Promise.all([
        getAllJobs(0, 20),
        getStats()
      ]);
      setJobs(jobsData);
      setStats(statsData);
    } catch (err) {
      console.error('Error loading initial data:', err);
    }
  };

  const handleSearch = async (searchData) => {
    setLoading(true);
    setError(null);
    setSearchPerformed(true);

    try {
      const results = await searchJobs(
        searchData.skills,
        searchData.location,
        searchData.experience
      );
      setJobs(results);
      
      // Check if we got demo jobs (they have source: "Demo")
      const hasDemoJobs = results.some(job => job.source === "Demo");
      setIsDemoMode(hasDemoJobs);
      
      // Refresh stats
      const statsData = await getStats();
      setStats(statsData);
    } catch (err) {
      setError('Failed to search jobs. Please try again.');
      console.error('Search error:', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="job-dashboard">
      <div className="container">
        <SearchBar onSearch={handleSearch} loading={loading} />
        
        {isDemoMode && (
          <div className="demo-banner">
            <h3>🎭 Demo Mode Active</h3>
            <p>You're seeing sample data. To get real jobs, add API keys to <code>app/config.py</code></p>
            <details>
              <summary>📘 How to get API keys (Free)</summary>
              <ol>
                <li><strong>Adzuna</strong>: Visit <a href="https://developer.adzuna.com/" target="_blank">developer.adzuna.com</a> → Sign up → Get free API keys</li>
                <li>Open <code>app/config.py</code> and replace <code>your_adzuna_app_id</code> and <code>your_adzuna_app_key</code></li>
                <li>Restart the backend server</li>
              </ol>
            </details>
          </div>
        )}
        
        {stats && (
          <div className="stats-bar">
            <div className="stat-item">
              <span className="stat-value">{stats.total_jobs}</span>
              <span className="stat-label">Total Jobs</span>
            </div>
            <div className="stat-item">
              <span className="stat-value">{stats.total_companies}</span>
              <span className="stat-label">Companies</span>
            </div>
            <div className="stat-item">
              <span className="stat-value">{jobs.length}</span>
              <span className="stat-label">Results Shown</span>
            </div>
          </div>
        )}

        {error && (
          <div className="error-message">
            ⚠️ {error}
          </div>
        )}

        {loading && (
          <div className="loading-state">
            <div className="spinner"></div>
            <p>Searching across multiple job portals...</p>
            <p className="loading-subtext">This may take a few moments</p>
          </div>
        )}

        {!loading && jobs.length === 0 && searchPerformed && (
          <div className="empty-state">
            <div className="empty-icon">📭</div>
            <h3>No jobs found</h3>
            <p>Try adjusting your search criteria or check back later</p>
          </div>
        )}

        {!loading && jobs.length === 0 && !searchPerformed && (
          <div className="empty-state">
            <div className="empty-icon">🔍</div>
            <h3>Start Your Job Search</h3>
            <p>Enter your skills, location, and experience level to find jobs</p>
          </div>
        )}

        {!loading && jobs.length > 0 && (
          <div className="jobs-grid">
            {jobs.map((job) => (
              <JobCard key={job.id} job={job} />
            ))}
          </div>
        )}
      </div>
    </div>
  );
};

export default JobDashboard;
