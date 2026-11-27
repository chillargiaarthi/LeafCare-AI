import React from 'react';
import { Download, ChevronRight, ShieldAlert, BookOpen } from 'lucide-react';
import { ReliableSources } from './ReliableSources';

export const AnalysisReportScreen = ({ result,  onDownloadReport, onOpenTreatmentGuide }) => {
  return (
    <div>
      <div className="report-header-row">
        <div>
          <h1 className="page-heading">Analysis Report</h1>
          <p className="page-subheading" style={{ marginBottom: 0 }}>
            Complete details of detected disease, severity and recommended treatment.
          </p>
        </div>
        <button className="btn-coral" onClick={onDownloadReport}>
          <Download size={16} />
          <span>Download PDF Report</span>
        </button>
      </div>

      {/* TOP ROW: Leaf Analysis, Grad-CAM Explanation, Severity Analysis */}
      <div className="report-grid-top">
        {/* A. Leaf Analysis Card */}
        <div className="pastel-card" style={{ padding: '20px' }}>
          <div className="result-card-label">
            <span style={{ color: '#FF9D9D' }}>🍃</span>
            <span>Leaf Analysis</span>
          </div>

          <div className="report-leaf-box">
            <img
              src={result.previewUrl}
              alt="Leaf"
              className="report-leaf-img"
            />
            <div className="report-leaf-meta">
              <div className="report-meta-item">
                <span style={{ color: '#64748B' }}>Plant</span>
                <span style={{ fontWeight: 700, color: '#172333' }}>{result.crop}</span>
              </div>
              <div className="report-meta-item">
                <span style={{ color: '#64748B' }}>Disease</span>
                <span style={{ fontWeight: 700, color: '#172333' }}>{result.disease}</span>
              </div>
              <div className="report-meta-item">
                <span style={{ color: '#64748B' }}>Confidence</span>
                <span style={{ fontWeight: 700, color: '#172333' }}>{result.confidence}</span>
              </div>
              <div className="report-meta-item" style={{ borderBottom: 'none' }}>
                <span style={{ color: '#64748B' }}>Severity</span>
                <span style={{ fontWeight: 700, color: '#D96024' }}>
                  {result.severityLevel} ({result.severityPct}%)
                </span>
              </div>
            </div>
          </div>
        </div>

        {/* B. Grad-CAM Explanation Card */}
        <div className="pastel-card" style={{ padding: '20px' }}>
          <div className="result-card-label">
            <span style={{ color: '#F59E0B' }}>🔍</span>
            <span>Grad-CAM Explanation</span>
          </div>

          <div className="report-gradcam-box">
            <img
              src={result.gradcamUrl || '/sample_images/tomato_gradcam.jpg'}
              alt="Grad-CAM"
              className="report-gradcam-img"
            />
            <div className="report-vertical-legend">
              <span style={{ fontSize: '0.66rem', color: '#64748B', fontWeight: 600 }}>High</span>
              <div className="vertical-gradient-bar"></div>
              <span style={{ fontSize: '0.66rem', color: '#64748B', fontWeight: 600 }}>Low</span>
            </div>
          </div>
        </div>

        {/* C. Severity Analysis Radial Gauge */}
        <div className="pastel-card" style={{ padding: '20px' }}>
          <div className="result-card-label">
            <span style={{ color: '#10B981' }}>📊</span>
            <span>Severity Analysis</span>
          </div>

          <div className="circular-gauge-container">
            <div className="gauge-circle-outer">
              <svg width="110" height="110" viewBox="0 0 110 110">
                <circle
                  cx="55"
                  cy="55"
                  r="45"
                  fill="none"
                  stroke="#F3F0E6"
                  strokeWidth="10"
                />
                <circle
                  cx="55"
                  cy="55"
                  r="45"
                  fill="none"
                  stroke="#FFC5AA"
                  strokeWidth="10"
                  strokeDasharray="283"
                  strokeDashoffset={283 - (283 * result.severityPct) / 100}
                  strokeLinecap="round"
                  transform="rotate(-90 55 55)"
                />
              </svg>
              <div className="gauge-center-text">{result.severityPct}%</div>
            </div>

            <div style={{ fontWeight: 700, fontSize: '1rem', marginTop: '8px', color: '#172333' }}>
              {result.severityLevel}
            </div>
            <div style={{ fontSize: '0.74rem', color: '#64748B', marginTop: '2px', textAlign: 'center' }}>
              {result.severityDescription || `Affected leaf area is calculated at ${result.severityPct}%.`}
            </div>
          </div>
        </div>
      </div>

      {/* Statutory Pesticide Safety Disclaimer */}
      {result.disclaimer && (
        <div style={{
          backgroundColor: '#FFFBEB',
          border: '1px solid #FDE68A',
          borderRadius: '12px',
          padding: '12px 18px',
          display: 'flex',
          gap: '12px',
          alignItems: 'center',
          marginBottom: '20px'
        }}>
          <ShieldAlert size={22} color="#D97706" style={{ flexShrink: 0 }} />
          <div style={{ fontSize: '0.76rem', color: '#92400E', lineHeight: 1.4 }}>
            {result.disclaimer}
          </div>
        </div>
      )}

      {/* BOTTOM ROW: Treatment Recommendation, Sources for Recommendation, Analysis History */}
      <div className="report-grid-bottom">
        {/* D. Treatment Recommendation Breakdown Card */}
        <div className="pastel-card" style={{ padding: '22px' }}>
          <div className="result-card-label">
            <span style={{ color: '#10B981' }}>🧪</span>
            <span>Treatment Recommendation</span>
          </div>



          <div className="treatment-spec-item">
            <div className="treatment-spec-title">Recommended Solution</div>
            <div className="treatment-spec-desc">{result.solution}</div>
          </div>

          <div className="treatment-spec-item">
            <div className="treatment-spec-title">Application Method</div>
            <div className="treatment-spec-desc">{result.method}</div>
          </div>

          <div className="treatment-spec-item">
            <div className="treatment-spec-title">Dosage</div>
            <div className="treatment-spec-desc">{result.dosage}</div>
          </div>

          <div className="treatment-spec-item">
            <div className="treatment-spec-title">Application Frequency</div>
            <div className="treatment-spec-desc">{result.frequency}</div>
          </div>

          <div className="treatment-spec-item" style={{ marginBottom: 0 }}>
            <div className="treatment-spec-title">Additional Measures</div>
            <div className="treatment-spec-desc">
              <ul style={{ paddingLeft: '16px', margin: '4px 0 0 0' }}>
                {result.measures && result.measures.map((m, idx) => (
                  <li key={idx} style={{ marginBottom: '3px' }}>{m}</li>
                ))}
              </ul>
            </div>
          </div>

          {result.evidence?.length > 0 && (
            <div className="treatment-evidence-note">
              Evidence mapping: {result.evidence.map((item) => `${item.field} → source ${item.source_indices.join(' & ')}`).join(' · ')}
            </div>
          )}
        </div>

        {/* E. Sources for Recommendation */}
        <div className="pastel-card" style={{ padding: '22px' }}>
          <div className="result-card-label">
            <span style={{ color: '#D97706' }}>📖</span>
            <span>Reliable Sources &amp; Treatment References</span>
          </div>

          <ReliableSources sources={result.sources} />

          {onOpenTreatmentGuide && (
            <button
              type="button"
              className="btn-mint"
              style={{ marginTop: '14px', width: '100%', justifyContent: 'center' }}
              onClick={() => onOpenTreatmentGuide(result)}
              title={`Open the Treatment Guide for ${result.crop} - ${result.disease}`}
            >
              <BookOpen size={16} />
              <span>View in Treatment Guide</span>
            </button>
          )}
        </div>

        
      </div>
    </div>
  );
};
