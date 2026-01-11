import React, { useEffect, useState } from 'react';
import api from '../api';
import Modal from '../components/Modal';
import QuizCard from '../components/QuizCard';

const History = () => {
    const [quizzes, setQuizzes] = useState([]);
    const [loading, setLoading] = useState(true);
    const [selectedQuiz, setSelectedQuiz] = useState(null);
    const [modalOpen, setModalOpen] = useState(false);

    useEffect(() => {
        fetchHistory();
    }, []);

    const fetchHistory = async () => {
        try {
            const res = await api.get('/history');
            setQuizzes(res.data);
        } catch (err) {
            console.error(err);
        } finally {
            setLoading(false);
        }
    };

    const openDetails = async (id) => {
        try {
            const res = await api.get(`/quiz/${id}`);
            setSelectedQuiz(res.data);
            setModalOpen(true);
        } catch (err) {
            console.error(err);
        }
    };

    return (
        <div className="glass-card">
            <h2>History</h2>
            {loading ? (
                <div className="spinner"></div>
            ) : quizzes.length === 0 ? (
                <p>No quizzes generated yet.</p>
            ) : (
                <table>
                    <thead>
                        <tr>
                            <th>ID</th>
                            <th>Title</th>
                            <th>Topic</th>
                            <th>Date</th>
                            <th>Action</th>
                        </tr>
                    </thead>
                    <tbody>
                        {quizzes.map((quiz) => (
                            <tr key={quiz.id}>
                                <td>{quiz.id}</td>
                                <td>{quiz.title}</td>
                                <td><a href={quiz.url} target="_blank" rel="noopener noreferrer" style={{ color: 'var(--accent-color)' }}>Link</a></td>
                                <td>{new Date(quiz.created_at).toLocaleDateString()}</td>
                                <td>
                                    <button className="btn btn-secondary" onClick={() => openDetails(quiz.id)}>
                                        Details
                                    </button>
                                </td>
                            </tr>
                        ))}
                    </tbody>
                </table>
            )}

            <Modal isOpen={modalOpen} onClose={() => setModalOpen(false)} title={selectedQuiz?.title}>
                {selectedQuiz && (
                    <div>
                        <p style={{ marginBottom: '2rem', color: 'var(--text-secondary)' }}>{selectedQuiz.summary}</p>
                        <div className="quiz-section">
                            {selectedQuiz.questions.map((q, idx) => (
                                <QuizCard key={idx} index={idx} questionData={q} />
                            ))}
                        </div>
                        <div style={{ marginTop: '2rem' }}>
                            <h4>Related:</h4>
                            <p>{selectedQuiz.related_topics.join(', ')}</p>
                        </div>
                    </div>
                )}
            </Modal>
        </div>
    );
};

export default History;
