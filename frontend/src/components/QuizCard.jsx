import React, { useState } from 'react';

const QuizCard = ({ questionData, index }) => {
    const [showAnswer, setShowAnswer] = useState(false);

    return (
        <div className="question-card">
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
                <h3 style={{ margin: 0 }}>Question {index + 1}</h3>
                <span className={`difficulty-badge diff-${questionData.difficulty}`}>
                    {questionData.difficulty}
                </span>
            </div>

            <p style={{ fontSize: '1.1rem', margin: '1rem 0' }}>{questionData.question}</p>

            <div className="options-grid">
                {questionData.options.map((option, idx) => (
                    <div
                        key={idx}
                        className={`option-item ${showAnswer && option === questionData.answer ? 'correct-answer' : ''}`}
                        style={{ opacity: showAnswer && option !== questionData.answer ? 0.5 : 1 }}
                    >
                        {option}
                    </div>
                ))}
            </div>

            {showAnswer ? (
                <div style={{ marginTop: '1.5rem', padding: '1rem', background: 'rgba(59, 130, 246, 0.1)', borderRadius: '8px' }}>
                    <strong>Explanation:</strong> {questionData.explanation}
                </div>
            ) : (
                <button
                    className="btn btn-secondary"
                    style={{ marginTop: '1.5rem', width: '100%' }}
                    onClick={() => setShowAnswer(true)}
                >
                    Show Answer
                </button>
            )}
        </div>
    );
};

export default QuizCard;
