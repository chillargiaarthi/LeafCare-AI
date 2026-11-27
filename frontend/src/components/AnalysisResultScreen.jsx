import React from 'react';
import { Leaf, ArrowRight, Sparkles, CheckCircle2 } from 'lucide-react';

export const DetectionDetails = ({ result }) => {
  const { crop, disease, confidence, severityLevel, severityPct } = result;

  const getSeverityBadgeClass = (level) => {
    if (level === 'Low' || level === 'Mild' || level === 'Healthy') return 'badge-severity-mild';
    if (level === 'Medium' || level === 'Moderate') return 'badge-severity-moderate';
    return 'badge-severity-severe';
  };

  return (
    <div className="details-card">
      <div className="result-card-label">
        <span style={{ color: '#FF9D9D' }}>📋</span>
        <span>Detected Details</span>
      </div>

      <div style={{ flex: 1, display: 'flex', flexDirection: 'column', justifyContent: 'center' }}>
        <div className="detail-row">
          <div className="detail-label-group">
            <span style={{ color: '#10B981' }}>🌱</span>
            <span>Plant</span>
          </div>
          <span className="detail-value">{crop}</span>
        </div>

        <div className="detail-row">
          <div className="detail-label-group">
            <span style={{ color: '#F59E0B' }}>🦠</span>
            <span>Disease</span>
          </div>
          <span className="detail-value">{disease}</span>
        </div>

        <div className="detail-row">
          <div className="detail-label-group">
            <span style={{ color: '#3B82F6' }}>📊</span>
            <span>Confidence</span>
          </div>
          <span className="detail-value">{confidence}</span>
        </div>

        <div className="detail-row">
          <div className="detail-label-group">
            <span style={{ color: '#EC4899' }}>📈</span>
            <span>Severity</span>
          </div>
          <span className={getSeverityBadgeClass(severityLevel)}>
            {severityLevel} ({severityPct}%)
          </span>
        </div>

        {result.top3 && result.top3.length > 1 && (
          <div style={{ marginTop: '12px', paddingTop: '10px', borderTop: '1px solid #F1EEE8' }}>
            <div style={{ fontSize: '0.72rem', fontWeight: 700, color: '#94A3B8', textTransform: 'uppercase', marginBottom: '6px', letterSpacing: '0.5px' }}>
              Top Prediction Margins
            </div>
            {result.top3.slice(1).map((pred, i) => (
              <div key={i} style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.76rem', color: '#64748B', marginBottom: '3px' }}>
                <span style={{ overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap', maxWidth: '170px' }}>
                  {pred.class_name.replace(/___/g, ': ').replace(/_/g, ' ')}
                </span>
                <span style={{ fontWeight: 600, color: '#475569' }}>{pred.percentage}</span>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};

export const GradCAMViewer = ({ gradcamUrl }) => {
  return (
    <div className="result-image-card">
      <div className="result-card-label">
        <Sparkles size={16} color="#FF9D9D" />
        <span>Grad-CAM Explanation</span>
      </div>
      <div className="image-preview-box">
        <img
          src={gradcamUrl || '/sample_images/tomato_gradcam.jpg'}
          alt="Grad-CAM Activation Map"
        />
      </div>
      <div className="legend-bar-container">
        <div className="legend-gradient"></div>
        <div className="legend-labels">
          <span>Low Importance</span>
          <span>High Importance</span>
        </div>
      </div>
    </div>
  );
};

export const SeverityCard = ({ severityLevel, severityPct, explanation }) => {
  const getSeverityExplanation = (level, pct) => {
    if (level === 'Healthy' || pct === 0) {
      return 'Foliage exhibits uniform green pigmentation (0.0% affected area).';
    }
    if (level === 'Low' || level === 'Mild' || pct <= 20) {
      return `Low foliar symptoms covering approximately ${pct}% of leaf area (0%–20% threshold).`;
    }
    if (level === 'Medium' || level === 'Moderate' || pct <= 50) {
      return `Medium foliar symptoms covering approximately ${pct}% of leaf area (20%–50% threshold).`;
    }
    return `High foliar symptoms covering approximately ${pct}% of leaf area (50%–100% threshold).`;
  };

  return (
    <div className="pastel-card" style={{ padding: '22px' }}>
      <div className="result-card-label">
        <span style={{ color: '#22C55E' }}>🍃</span>
        <span>Severity Estimation</span>
      </div>

      <div style={{ display: 'flex', alignItems: 'center', gap: '16px', margin: '14px 0 8px 0' }}>
        <div style={{
          width: '42px',
          height: '42px',
          borderRadius: '50%',
          backgroundColor: '#EEF8CD',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          fontSize: '1.2rem'
        }}>
          🌿
        </div>
        <div style={{ flex: 1 }}>
          <div className="progress-track">
            <div
              className="progress-fill"
              style={{ width: `${Math.max(severityPct, 8)}%` }}
            ></div>
          </div>
        </div>
        <div style={{ fontSize: '1.15rem', fontWeight: 700, color: '#172333' }}>
          {severityPct}%
        </div>
      </div>

      <div style={{ fontSize: '0.92rem', fontWeight: 700, color: '#172333', marginTop: '6px' }}>
        {severityLevel}
      </div>
      <div style={{ fontSize: '0.8rem', color: '#64748B', marginTop: '2px' }}>
        {explanation || getSeverityExplanation(severityLevel, severityPct)}
      </div>
      <div style={{ fontSize: '0.70rem', color: '#94A3B8', marginTop: '6px', fontStyle: 'italic' }}>
        Experimental colour-based estimate; not a validated disease severity measurement.
      </div>
    </div>
  );
};

export const TreatmentCard = ({ solution, method, frequency, onViewFullReport }) => {
  const formatFrequency = (freq) => {
    if (!freq) return 'Apply as per local agricultural extension guidance';
    const trimmed = freq.trim();
    if (/^(every|once every|as needed|immediate|fortnightly|weekly)/i.test(trimmed)) {
      return trimmed;
    }
    return `Apply once every ${trimmed}`;
  };

  return (
    <div className="pastel-card" style={{ padding: '22px' }}>
      <div className="result-card-label">
        <span style={{ color: '#059669' }}>🧪</span>
        <span>Treatment Recommendation</span>
      </div>

      <ul style={{ listStyle: 'none', padding: 0, margin: '12px 0 16px 0', fontSize: '0.86rem', color: '#172333' }}>
        <li style={{ display: 'flex', alignItems: 'flex-start', gap: '8px', marginBottom: '8px' }}>
          <span style={{ color: '#10B981', fontWeight: 'bold' }}>•</span>
          <span>{solution}</span>
        </li>
        <li style={{ display: 'flex', alignItems: 'flex-start', gap: '8px', marginBottom: '8px' }}>
          <span style={{ color: '#10B981', fontWeight: 'bold' }}>•</span>
          <span>{method}</span>
        </li>
        <li style={{ display: 'flex', alignItems: 'flex-start', gap: '8px' }}>
          <span style={{ color: '#10B981', fontWeight: 'bold' }}>•</span>
          <span>{formatFrequency(frequency)}</span>
        </li>
      </ul>

      <button className="btn-mint" onClick={onViewFullReport}>
        <span>View Detailed Recommendation</span>
        <ArrowRight size={15} />
      </button>
    </div>
  );
};

export const AnalysisResultScreen = ({ result, onViewReport }) => {
  return (
    <div>
      <div style={{ display: 'flex', alignItems: 'center', gap: '14px', marginBottom: '22px' }}>
        <div style={{
          width: '38px',
          height: '38px',
          borderRadius: '50%',
          backgroundColor: '#BBF1D2',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          color: '#15803D'
        }}>
          <CheckCircle2 size={24} strokeWidth={2.4} />
        </div>
        <div>
          <h1 className="page-heading" style={{ marginBottom: '2px', fontSize: '1.65rem' }}>
            Analysis Result
          </h1>
          <p className="page-subheading" style={{ marginBottom: 0 }}>
            {result.isUncertain
              ? 'Analysis completed with diagnostic uncertainty advisory'
              : 'AI screening completed — educational decision support'}
          </p>
        </div>
      </div>

      {result.isUncertain && (
        <div style={{
          backgroundColor: '#FFFBEB',
          border: '1px solid #FCD34D',
          borderRadius: '12px',
          padding: '14px 18px',
          marginBottom: '20px',
          display: 'flex',
          alignItems: 'flex-start',
          gap: '12px'
        }}>
          <span style={{ fontSize: '1.3rem' }}>⚠️</span>
          <div>
            <div style={{ fontWeight: 700, color: '#B45309', fontSize: '0.92rem' }}>
              Low Confidence / Diagnostic Uncertainty Advisory
            </div>
            <div style={{ fontSize: '0.84rem', color: '#92400E', marginTop: '3px', lineHeight: 1.5 }}>
              {result.uncertaintyMessage || 'Diagnostic certainty is low. Chemical treatment recommendations are withheld to protect plant health.'}
            </div>
          </div>
        </div>
      )}

      {/* Top 3 Columns: Uploaded Image, Grad-CAM, Detected Details */}
      <div className="result-top-grid">
        <div className="result-image-card">
          <div className="result-card-label">
            <Leaf size={16} color="#10B981" />
            <span>Uploaded Image</span>
          </div>
          <div className="image-preview-box">
            <img src={result.previewUrl} alt="Leaf under inspection" />
          </div>
        </div>

        <GradCAMViewer gradcamUrl={result.gradcamUrl} />

        <DetectionDetails result={result} />
      </div>

      {/* Bottom 2 Columns: Severity Estimation, Treatment Recommendation */}
      <div className="result-bottom-grid">
        <SeverityCard
          severityLevel={result.severityLevel}
          severityPct={result.severityPct}
          explanation={result.severityDescription}
        />

        <TreatmentCard
          solution={result.solution}
          method={result.method}
          frequency={result.frequency}
          onViewFullReport={onViewReport}
        />
      </div>
    </div>
  );
};
