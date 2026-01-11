import React, { useState } from 'react';
import api from '../api';
import QuizCard from '../components/QuizCard';

const Generator = () => {
    const [url, setUrl] = useState('');
    const [loading, setLoading] = useState(false);
    const [result, setResult] = useState(null);
    const [error, setError] = useState(null);

    const handleGenerate = async () => {
        if (!url) return;
        setLoading(true);
        setError(null);
        setResult(null);

        try {
            const response = await api.post('/generate', { url });
            setResult(response.data);
        } catch (err) {
            console.error(err);
            setError(err.response?.data?.detail || "Failed to generate quiz. Please check the URL.");
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="glass-card">
            <div style={{ marginBottom: '2rem', textAlign: 'center' }}>
                <h2 style={{ marginBottom: '1rem' }}>Generate New Quiz</h2>
                <div style={{ display: 'flex', gap: '1rem', maxWidth: '600px', margin: '0 auto' }}>
                    <input
                        type="text"
                        placeholder="Enter Wikipedia URL (e.g., https://en.wikipedia.org/wiki/Quantum_computing)"
                        value={url}
                        onChange={(e) => setUrl(e.target.value)}
                    />
                    <button
                        className="btn btn-primary"
                        onClick={handleGenerate}
                        disabled={loading}
                    >
                        {loading ? 'Generating...' : 'Generate Quiz'}
                    </button>
                </div>
                {error && <p style={{ color: 'var(--error-color)', marginTop: '1rem' }}>{error}</p>}
            </div>

            {loading && (
                <div style={{ textAlign: 'center', padding: '4rem' }}>
                    <div className="spinner"></div>
                    <p>Scraping Article & Generating Questions...</p>
                </div>
            )}

            {result && (
                <div className="animate-fade-in">
                    <div style={{ marginBottom: '2rem', textAlign: 'center' }}>
                        <h2>{result.title}</h2>
                        <p style={{ color: 'var(--text-secondary)', maxWidth: '800px', margin: '0 auto' }}>{result.summary}</p>
                    </div>

                    <div style={{ display: 'grid', gridTemplateColumns: '1fr', gap: '2rem' }}>
                        <div className="quiz-section">
                            {result.questions.map((q, idx) => (
                                <QuizCard key={idx} index={idx} questionData={q} />
                            ))}
                        </div>

                        <div className="glass-card" style={{ background: 'rgba(30, 41, 59, 0.4)' }}>
                            <h3>Related Topics</h3>
                            <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap' }}>
                                {result.related_topics.map((topic, idx) => (
                                    <span key={idx} style={{ background: 'rgba(255,255,255,0.1)', padding: '0.5rem 1rem', borderRadius: '20px', fontSize: '0.9rem' }}>
                                        {topic}
                                    </span>
                                ))}
                            </div>
                        </div>

                        <div className="glass-card" style={{ background: 'rgba(30, 41, 59, 0.4)' }}>
                            <h3>Sections Scraped</h3>
                            <ul style={{ paddingLeft: '1.2rem', color: 'var(--text-secondary)' }}>
                                {result.sections && result.sections.map((sec, idx) => (
                                    <li key={idx}>{sec}</li>
                                ))}
                            </ul>
                        </div>
                    </div>
                </div>
            )}
        </div>
    );
};

export default Generator;
