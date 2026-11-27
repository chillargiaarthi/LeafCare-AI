import React, { useState } from 'react';
import { Sidebar, Header } from './components/Navigation';
import { UploadCard } from './components/UploadCard';
import { AnalysisResultScreen } from './components/AnalysisResultScreen';
import { AnalysisReportScreen } from './components/AnalysisReportScreen';
import { TreatmentGuideView, AboutView } from './components/AdditionalViews';


const BACKEND_URL = import.meta.env.VITE_API_URL ?? (import.meta.env.DEV ? "http://127.0.0.1:8000" : "");

function App() {
  const [activeTab, setActiveTab] = useState('home');
  const [currentView, setCurrentView] = useState('upload');
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [errorMessage, setErrorMessage] = useState('');
  // Disease the Treatment Guide should jump to (set when a recommendation source is clicked)
  const [guideFocus, setGuideFocus] = useState(null);

  // Active analysis result state initialized from first history item
  const [activeResult, setActiveResult] = useState(null);

  const handleImageSelected = async ({ file }) => {
    setIsAnalyzing(true);
    setErrorMessage('');

    const formData = new FormData();
    formData.append("file", file);

    const controller = new AbortController();
    const timeoutId = setTimeout(() => controller.abort(), 30000);

    try {
      const response = await fetch(`${BACKEND_URL}/analyze`, {
        method: "POST",
        body: formData,
        signal: controller.signal,
      });

      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        throw new Error(errorData.detail || `Inference server responded with code ${response.status}`);
      }

      const data = await response.json();

      const newAnalysis = {
        crop: data.crop,
        disease: data.disease,
        scientific_name: data.scientific_name,
        confidence: data.confidence,
        severityLevel: data.severity_level,
        severityPct: data.severity_pct,
        severityDescription: data.severity_description,
        previewUrl: data.preview_url,
        gradcamUrl: data.gradcam_url,
        solution: data.solution,
        method: data.method,
        dosage: data.dosage,
        frequency: data.frequency,
        measures: data.measures,
        supporting_source: data.supporting_source || "",
        evidence_quote: data.evidence_quote || "",
        registration_status: data.registration_status || "",
        resistance_group: data.resistance_group || "",
        pre_harvest_interval_days: data.pre_harvest_interval_days,
        re_entry_interval_hours: data.re_entry_interval_hours,
        sources: data.sources,
        evidence: data.evidence || [],
        treatmentOrigin: data.treatment_origin || null,
        disclaimer: data.disclaimer,
        top3: data.top_3_predictions || [],
        leafDetected: data.leaf_detected !== undefined ? data.leaf_detected : true,
        isUncertain: data.is_uncertain || false,
        uncertaintyMessage: data.uncertainty_message || null,
        confidenceMargin: data.confidence_margin || null
      };

      setActiveResult(newAnalysis);
      setCurrentView('result');
      setActiveTab('analyze');
    } catch (err) {
      console.error("Backend inference error:", err);
      if (err.name === 'AbortError') {
        setErrorMessage("Inference request timed out after 30 seconds. Please try again with a clearer leaf photograph.");
      } else {
        setErrorMessage(`Backend inference error: ${err.message}. Please ensure the FastAPI server is running on port 8000.`);
      }
    } finally {
      clearTimeout(timeoutId);
      setIsAnalyzing(false);
    }
  };

  const handleSelectTab = (tabId) => {
  setActiveTab(tabId);

  if (tabId === 'treatment') {
    setGuideFocus(null);
  }

  if (tabId === 'home') {
    setCurrentView('upload');
  } else if (tabId === 'analyze') {
    setCurrentView(activeResult ? 'result' : 'upload');
  }
};
  // Open the detailed Treatment Guide page for the given analysis result
  const handleOpenTreatmentGuide = (res) => {
    setGuideFocus(res || null);
    setActiveTab('treatment');
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };



  // Real PDF Report Download from Backend
  const handleDownloadReport = async () => {
    if (!activeResult) {
  alert('No analysis result is available. Please analyze a leaf first.');
  return;
}
    let downloadUrl = null;
    try {
      const payload = {
        crop: activeResult.crop,
        disease: activeResult.disease,
        scientific_name: activeResult.scientific_name || "N/A",
        confidence: activeResult.confidence,
        severity_level: activeResult.severityLevel,
        severity_pct: activeResult.severityPct,
        severity_description: activeResult.severityDescription || "",
        solution: activeResult.solution,
        dosage: activeResult.dosage,
        method: activeResult.method,
        frequency: activeResult.frequency,
        measures: activeResult.measures || [],
        supporting_source: activeResult.supporting_source || "",
        evidence_quote: activeResult.evidence_quote || "",
        registration_status: activeResult.registration_status || "",
        resistance_group: activeResult.resistance_group || "",
        pre_harvest_interval_days: activeResult.pre_harvest_interval_days,
        re_entry_interval_hours: activeResult.re_entry_interval_hours,
        sources: activeResult.sources || [],
        evidence: activeResult.evidence || [],
        treatment_origin: activeResult.treatmentOrigin || "",
        disclaimer: activeResult.disclaimer || "",
        preview_base64: activeResult.previewUrl,
        gradcam_base64: activeResult.gradcamUrl
      
      };

      const resp = await fetch(`${BACKEND_URL}/download-report`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload)
      });

if (!resp.ok) {
  const errorText = await resp.text();
  throw new Error(`PDF generation failed (${resp.status}): ${errorText}`);
}

      const blob = await resp.blob();
      downloadUrl = window.URL.createObjectURL(blob);
      const link = document.createElement('a');
      link.href = downloadUrl;
      link.download = `LeafCare_AI_Report_${activeResult.crop}_${activeResult.disease.replace(/\s+/g, '_')}.pdf`;
      document.body.appendChild(link);
      link.click();
      link.remove();
    } catch (e) {
      console.error("PDF download failed:", e);
      alert("Failed to download PDF report. Ensure backend is running.");
    } finally {
      if (downloadUrl) {
  setTimeout(() => window.URL.revokeObjectURL(downloadUrl), 1000);
}
    }
  };

  return (
    <div className="app-container">
      {/* Decorative soft organic background leaf shapes */}
      <svg className="bg-decor-left" viewBox="0 0 200 300" fill="none">
        <path d="M10 280C50 200 30 110 140 40C90 120 120 200 40 280Z" fill="#EEF8CD" />
        <path d="M30 290C70 230 60 150 160 90C110 160 130 240 50 290Z" fill="#BBF1D2" fillOpacity="0.5" />
      </svg>
      <svg className="bg-decor-right" viewBox="0 0 240 320" fill="none">
        <path d="M190 280C140 200 160 110 40 40C90 120 60 200 150 280Z" fill="#BBF1D2" fillOpacity="0.6" />
        <path d="M210 290C160 230 170 150 70 80C120 160 90 230 170 290Z" fill="#EEF8CD" fillOpacity="0.4" />
      </svg>

      {/* Fixed Left Sidebar */}
      <Sidebar activeTab={activeTab} onSelectTab={handleSelectTab} />

      {/* Main Content Area */}
      <div className="main-wrapper">
        <Header
          backAction={currentView !== 'upload' ? () => { setCurrentView('upload'); setActiveTab('home'); } : null}
          backLabel={currentView === 'report' ? 'Back to Analysis' : 'Back to Upload'}
          title={currentView === 'report' ? 'LeafCare AI Diagnostic Report' : null}
        />

        <main className="page-content">
          {errorMessage && (
            <div style={{
              backgroundColor: '#FEE2E2',
              border: '1px solid #FCA5A5',
              padding: '12px 18px',
              borderRadius: '12px',
              color: '#991B1B',
              fontSize: '0.86rem',
              marginBottom: '20px',
              textAlign: 'center'
            }}>
              ⚠️ {errorMessage}
            </div>
          )}

          {/* Loading Overlay */}
          {isAnalyzing && (
            <div style={{
              position: 'fixed',
              top: 0,
              left: 0,
              width: '100vw',
              height: '100vh',
              background: 'rgba(255, 255, 255, 0.88)',
              display: 'flex',
              flexDirection: 'column',
              alignItems: 'center',
              justifyContent: 'center',
              zIndex: 100
            }}>
              <div style={{
                width: '48px',
                height: '48px',
                border: '4px solid #F1EEE8',
                borderTop: '4px solid #FF9D9D',
                borderRadius: '50%',
                animation: 'spin 0.8s linear infinite'
              }}></div>
              <style>{`@keyframes spin { 0% { transform: rotate(0deg); } 100% { transform: rotate(360deg); } }`}</style>
              <div style={{ marginTop: '16px', fontWeight: 700, color: '#172333', fontSize: '1.05rem' }}>
                Executing Two-Stage Leaf Diagnostic Pipeline...
              </div>
              <div style={{ fontSize: '0.84rem', color: '#64748B', marginTop: '4px' }}>
                Stage 1: Leaf Detection &amp; Quality Check &rarr; Stage 2: Disease Classification &amp; Grad-CAM
              </div>
            </div>
          )}

          {/* Views */}
          {activeTab === 'treatment' && (
            <TreatmentGuideView
              key={guideFocus ? `${guideFocus.crop}|${guideFocus.disease}` : 'all'}
              focus={guideFocus}
              onClearFocus={() => setGuideFocus(null)}
            />
          )}
          {activeTab === 'about' && <AboutView />}

          {(activeTab === 'home' || activeTab === 'analyze'  ) && (
            <>
              {currentView === 'upload' && (
                <UploadCard onImageSelected={handleImageSelected} />
              )}

              {currentView === 'result' && (
                <AnalysisResultScreen
                  result={activeResult}
                  onViewReport={() => {
                    setCurrentView('report');
                    setActiveTab('analyze');
                  }}
                />
              )}

              {currentView === 'report' && activeResult && (
  <AnalysisReportScreen
    result={activeResult}
    onDownloadReport={handleDownloadReport}
    onOpenTreatmentGuide={handleOpenTreatmentGuide}
  />
)}
            </>
          )}
        </main>
      </div>
    </div>
  );
}

export default App;
