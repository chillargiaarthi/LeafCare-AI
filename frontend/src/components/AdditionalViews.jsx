import React, { useState, useEffect, useRef } from 'react';
import { PLANT_CLASSES } from '../data/knowledgeBase';
import { Search, X, ArrowLeft, ExternalLink, ShieldAlert, CheckCircle2 } from 'lucide-react';

// Backend returns short names ("Early Blight") while the guide uses full names
// ("Early Blight (Alternaria solani)"), so compare without the parenthetical part.
const normalizeDisease = (name = '') =>
  name.toLowerCase().replace(/\(.*?\)/g, '').replace(/[^a-z0-9]+/g, ' ').trim();

const findGuideKey = (focus) => {
  if (!focus) return null;
  const crop = (focus.crop || '').toLowerCase();
  const disease = normalizeDisease(focus.disease);
  const sameCrop = Object.entries(PLANT_CLASSES).filter(
    ([, d]) => d.crop && d.crop.toLowerCase() === crop && d.solution
  );
  const exact = sameCrop.find(([, d]) => d.disease.toLowerCase() === (focus.disease || '').toLowerCase());
  if (exact) return exact[0];
  const loose = sameCrop.find(([, d]) => normalizeDisease(d.disease) === disease);
  return loose ? loose[0] : null;
};

const DISEASE_SYMPTOMS = {
  "Tomato___Early_blight": ["Brown lesions with concentric target-like rings", "Yellow tissue developing around older spots", "Damage usually begins on older, lower leaves"],
  "Tomato___Late_blight": ["Water-soaked, irregular dark lesions", "Rapid browning during cool, wet weather", "White growth may appear on leaf undersides"],
  "Tomato___Bacterial_spot": ["Small dark, water-soaked leaf spots", "Yellow halos around some lesions", "Raised or scabby spots may develop on fruit"],
  "Tomato___Leaf_Mold": ["Pale yellow patches on upper leaf surfaces", "Olive-green to brown mold beneath the leaf", "Lower leaves curl and dry as infection advances"],
  "Tomato___Septoria_leaf_spot": ["Numerous small circular spots with pale centres", "Dark margins and tiny black fruiting bodies", "Symptoms commonly start on lower leaves"],
  "Tomato___Spider_mites Two-spotted_spider_mite": ["Fine yellow or white stippling", "Bronzing and drying of affected leaves", "Fine webbing on leaf undersides in heavier infestations"],
  "Tomato___Target_Spot": ["Circular brown lesions with concentric rings", "Yellow halos around expanding lesions", "Premature leaf drop in severe infection"],
  "Tomato___Tomato_mosaic_virus": ["Mottled light- and dark-green leaf pattern", "Leaf distortion or narrowing", "Reduced and uneven plant growth"],
  "Tomato___Tomato_Yellow_Leaf_Curl_Virus": ["Upward curling of leaf margins", "Yellowing between veins", "Stunting and reduced fruit set"],
  "Potato___Early_blight": ["Dark brown target-like spots on older leaves", "Yellowing around expanding lesions", "Lower foliage dries first"],
  "Potato___Late_blight": ["Irregular water-soaked lesions", "Rapid darkening and collapse of foliage", "White sporulation may appear beneath lesions"],
  "Pepper,_bell___Bacterial_spot": ["Brown to dark-brown necrotic leaf spots", "Yellowish halos around some lesions", "Several separate spots that may merge as disease progresses"]
};

const DEFAULT_SYMPTOMS = [
  "Localized discoloration or tissue damage detected in the uploaded leaf",
  "Lesion pattern is consistent with the predicted class",
  "Inspect both leaf surfaces and nearby plants for progression"
];

const mergeGuideData = (focus, guideEntry) => ({
  ...guideEntry,
  ...Object.fromEntries(Object.entries(focus || {}).filter(([, value]) => value !== undefined && value !== null)),
  measures: focus?.measures?.length ? focus.measures : guideEntry.measures,
  sources: focus?.sources?.length ? focus.sources : guideEntry.sources
});

const DetailedTreatmentGuide = ({ focus, guideKey, guideEntry, onClearFocus }) => {
  const data = mergeGuideData(focus, guideEntry);
  const symptoms = DISEASE_SYMPTOMS[guideKey] || DEFAULT_SYMPTOMS;
  const steps = [
    {
      title: data.isHealthy ? "Continue routine monitoring" : "Remove affected material",
      body: data.measures?.[0] || "Remove severely affected leaves and fallen plant debris. Clean tools before using them on healthy plants."
    },
    {
      title: "Reduce conditions that favour spread",
      body: data.measures?.[1] || data.method
    },
    {
      title: data.isHealthy ? "Maintain plant health" : "Confirm before chemical treatment",
      body: data.measures?.[2] || "Check nearby leaves, stems and fruit. If symptoms continue to spread, confirm the diagnosis with a local agricultural extension officer or plant pathology laboratory."
    }
  ];

  return (
    <article className="treatment-article">
      <button type="button" className="guide-back-button" onClick={onClearFocus}>
        <ArrowLeft size={16} /> All treatment guides
      </button>

      <header className="treatment-article-hero">
        <div className="treatment-article-heading">
          <div className="guide-eyebrow">{data.crop} leaf disease identification and treatment</div>
          <h1>{data.disease}</h1>
          <p>
            Based on the uploaded photograph, the model's most likely diagnosis is <strong>{data.disease}</strong>
            {data.scientific_name && data.scientific_name !== 'N/A' ? <> ({data.scientific_name})</> : null}.
          </p>
          <div className="guide-confidence-note">
            <strong>Confidence:</strong> {data.confidence || "Preliminary visual assessment only"}. The exact pathogen and treatment suitability cannot be confirmed from a photograph alone.
          </div>
        </div>
        {data.previewUrl && (
          <img className="treatment-article-image" src={data.previewUrl} alt={`Uploaded ${data.crop} leaf`} />
        )}
      </header>

      <section className="guide-section">
        <h2>1. What symptoms are visible?</h2>
        <ul className="guide-check-list">
          {symptoms.map((symptom) => (
            <li key={symptom}><CheckCircle2 size={17} /> <span>{symptom}.</span></li>
          ))}
        </ul>
        <p className="guide-explainer">
          These symptoms are compatible with the predicted disease, but visually similar bacterial, fungal, viral, pest and environmental damage should be ruled out before applying a pesticide.
        </p>
      </section>

      <section className="guide-section">
        <h2>2. Recommended treatment</h2>
        <p>Start with these lower-risk measures while confirming the cause.</p>
        <div className="guide-step-grid">
          {steps.map((step, index) => (
            <div className="guide-step-card" key={step.title}>
              <span className="guide-step-number">{index + 1}</span>
              <div><h3>{step.title}</h3><p>{step.body}</p></div>
            </div>
          ))}
        </div>
      </section>

      <section className="guide-section">
        <h2>3. Which treatment should you use?</h2>
        <p>The knowledge base provides the following option for this diagnosis and measured severity.</p>
        <div className="guide-treatment-table-wrap">
          <table className="guide-treatment-table">
            <thead><tr><th>Diagnosis</th><th>Recommended solution</th><th>Dosage</th><th>Application</th></tr></thead>
            <tbody><tr>
              <td>{data.disease}<br /><span>{data.severityLevel || data.severityRange?.defaultLevel} severity</span></td>
              <td>{data.solution}</td>
              <td>{data.dosage}</td>
              <td>{data.method}<br /><span>{data.frequency}</span></td>
            </tr></tbody>
          </table>
        </div>
        <div className="guide-safety-note">
          <ShieldAlert size={21} />
          <p><strong>Important:</strong> {data.disclaimer || "This is a published recommendation, not a confirmed prescription. Check that the product is registered and labelled for the crop and disease in your location. Follow all protective-equipment, re-entry and pre-harvest instructions on the product label. Do not mix products unless the label explicitly permits it."}</p>
        </div>
      </section>

      <section className="guide-section">
        <h2>4. Reliable sources</h2>
        <div className="guide-reliable-sources">
          {data.sources?.map((src) => (
            <a key={`${src.name}-${src.url}`} href={src.url} target="_blank" rel="noreferrer">
              <span><strong>{src.name}</strong><small>Open authoritative guidance</small></span>
              <ExternalLink size={17} />
            </a>
          ))}
        </div>
      </section>

      <div className="guide-closing-question">
        <strong>To narrow the diagnosis:</strong> inspect whether spots began on older lower leaves or new growth, and whether they also appear on stems or fruit. Laboratory examination may still be needed for confirmation.
      </div>
    </article>
  );
};

export const TreatmentGuideView = ({ focus = null, onClearFocus }) => {
  const focusKey = findGuideKey(focus);
  const [searchTerm, setSearchTerm] = useState('');
  const [selectedCrop, setSelectedCrop] = useState(focusKey ? PLANT_CLASSES[focusKey].crop : 'All');
  const focusedCardRef = useRef(null);

  useEffect(() => {
    if (focusKey && focusedCardRef.current) {
      focusedCardRef.current.scrollIntoView({ behavior: 'smooth', block: 'center' });
    }
  }, [focusKey]);

  const entries = Object.entries(PLANT_CLASSES).filter(([, data]) => {
    const matchesCrop = selectedCrop === 'All' || data.crop === selectedCrop;
    const matchesSearch = data.disease.toLowerCase().includes(searchTerm.toLowerCase()) ||
                          data.solution.toLowerCase().includes(searchTerm.toLowerCase());
    return matchesCrop && matchesSearch;
  });

  if (focus && focusKey) {
    return (
      <DetailedTreatmentGuide
        focus={focus}
        guideKey={focusKey}
        guideEntry={PLANT_CLASSES[focusKey]}
        onClearFocus={onClearFocus}
      />
    );
  }

  return (
    <div>
      <div style={{ marginBottom: '24px' }}>
        <h1 className="page-heading">Treatment Guides</h1>
        <p className="page-subheading" style={{ marginBottom: 0 }}>
          Disease-specific treatment protocols with direct agricultural university, government, and extension references.
        </p>
      </div>

      {focus && (
        <div style={{
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
          gap: '12px',
          background: '#FFF4F4',
          border: '1px solid #FFD6D6',
          borderRadius: '12px',
          padding: '10px 16px',
          marginBottom: '18px',
          fontSize: '0.86rem',
          color: '#172333'
        }}>
          <span>
            {focusKey
              ? <>Showing treatment guidance for your diagnosis: <strong>{focus.crop} – {focus.disease}</strong></>
              : <>No guide entry found for <strong>{focus.crop} – {focus.disease}</strong>. Showing all entries.</>}
          </span>
          {onClearFocus && (
            <button
              type="button"
              onClick={onClearFocus}
              style={{
                display: 'flex', alignItems: 'center', gap: '4px',
                background: 'none', border: 'none', cursor: 'pointer',
                color: '#64748B', fontSize: '0.8rem', fontWeight: 600, whiteSpace: 'nowrap'
              }}
            >
              <X size={14} /> Show all
            </button>
          )}
        </div>
      )}

      <div style={{ display: 'flex', gap: '12px', marginBottom: '20px', flexWrap: 'wrap' }}>
        <div style={{
          display: 'flex',
          alignItems: 'center',
          gap: '8px',
          background: '#FFFFFF',
          padding: '8px 16px',
          borderRadius: '30px',
          border: '1px solid #E5E1D8',
          flex: '1',
          maxWidth: '400px'
        }}>
          <Search size={16} color="#94A3B8" />
          <input
            type="text"
            placeholder="Search disease, fungicide or treatment..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
            style={{ border: 'none', outline: 'none', width: '100%', fontSize: '0.88rem' }}
          />
        </div>

        {['All', 'Tomato', 'Potato', 'Bell Pepper'].map((c) => (
          <button
            key={c}
            onClick={() => setSelectedCrop(c)}
            style={{
              padding: '8px 18px',
              borderRadius: '20px',
              fontSize: '0.85rem',
              fontWeight: 600,
              backgroundColor: selectedCrop === c ? '#FF9D9D' : '#FFFFFF',
              color: selectedCrop === c ? '#FFFFFF' : '#172333',
              border: '1px solid #E5E1D8',
              boxShadow: selectedCrop === c ? '0 2px 8px rgba(255,157,157,0.3)' : 'none'
            }}
          >
            {c}
          </button>
        ))}
      </div>

      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(340px, 1fr))', gap: '18px' }}>
        {entries.map(([key, data]) => (
          <div
            key={key}
            ref={key === focusKey ? focusedCardRef : null}
            className={`pastel-card${key === focusKey ? ' guide-card-focused' : ''}`}
            style={{ padding: '20px' }}
          >
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: '8px' }}>
              <div>
                <span style={{
                  fontSize: '0.74rem',
                  fontWeight: 700,
                  textTransform: 'uppercase',
                  color: '#64748B',
                  letterSpacing: '0.5px'
                }}>
                  {data.crop}
                </span>
                <div style={{ fontSize: '1rem', fontWeight: 700, color: '#172333' }}>
                  {data.disease}
                </div>
              </div>
              <span className={data.isHealthy ? 'badge-severity-mild' : 'badge-severity-moderate'}>
                {data.severityRange.defaultLevel}
              </span>
            </div>

            <div style={{ fontSize: '0.84rem', color: '#334155', margin: '10px 0', borderTop: '1px solid #F1EEE8', paddingTop: '10px' }}>
              <strong>Recommended Solution:</strong> {data.solution}
            </div>

            <div style={{ fontSize: '0.82rem', color: '#64748B', marginBottom: '6px' }}>
              <strong>Dosage:</strong> {data.dosage}
            </div>

            <div style={{ fontSize: '0.82rem', color: '#64748B', marginBottom: '12px' }}>
              <strong>Frequency:</strong> {data.frequency}
            </div>

            <div style={{ fontSize: '0.76rem', color: '#94A3B8', lineHeight: 1.6 }}>
              {data.sources.length > 1 ? 'Treatment sources: ' : 'Treatment source: '}
              {data.sources.slice(0, 2).map((src, i) => (
                <React.Fragment key={src.url}>
                  {i > 0 && ' · '}
                  <a href={src.url} target="_blank" rel="noreferrer" className="guide-source-link">
                    {src.name}
                  </a>
                </React.Fragment>
              ))}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export const AboutView = () => {
  return (
    <div style={{ maxWidth: '840px' }}>
      <div style={{ marginBottom: '24px' }}>
        <h1 className="page-heading">About LeafCare AI</h1>
        <p className="page-subheading">
          An EfficientNet-B0-Based Framework for Multi-Class Plant Leaf Disease Classification and Treatment Recommendation.
        </p>
      </div>

      <div className="pastel-card" style={{ padding: '28px', marginBottom: '22px' }}>
        <h3 style={{ fontSize: '1.15rem', fontWeight: 700, marginBottom: '12px', color: '#172333' }}>
          🌿 Scientific Architecture & Pipeline
        </h3>
        <p style={{ fontSize: '0.92rem', color: '#475569', lineHeight: 1.6, marginBottom: '16px' }}>
          LeafCare AI applies a transfer-learned <strong>EfficientNet-B0 convolutional neural network</strong> to 15 distinct agricultural leaf condition classes across Tomato, Potato, and Bell Pepper, evaluated using the full PlantVillage colour dataset with a deduplicated, zero-leakage 70/15/15 stratified split.
        </p>

        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: '14px', margin: '18px 0' }}>
          <div style={{ background: '#FFF7F2', padding: '14px', borderRadius: '12px', border: '1px solid #FFE0D3' }}>
            <div style={{ fontWeight: 700, fontSize: '0.88rem', color: '#C05621' }}>EfficientNet-B0</div>
            <div style={{ fontSize: '0.78rem', color: '#7B341E', marginTop: '4px' }}>ImageNet transfer learning, AdamW optimizer, class-weighted cross-entropy with label smoothing.</div>
          </div>
          <div style={{ background: '#F0FDF4', padding: '14px', borderRadius: '12px', border: '1px solid #DCFCE7' }}>
            <div style={{ fontWeight: 700, fontSize: '0.88rem', color: '#15803D' }}>Grad-CAM XAI</div>
            <div style={{ fontSize: '0.78rem', color: '#14532D', marginTop: '4px' }}>Gradient-weighted class activation mapping for interpretability and visual verification.</div>
          </div>
          <div style={{ background: '#FEF9C3', padding: '14px', borderRadius: '12px', border: '1px solid #FEF08A' }}>
            <div style={{ fontWeight: 700, fontSize: '0.88rem', color: '#A16207' }}>Severity & Treatment</div>
            <div style={{ fontSize: '0.78rem', color: '#713F12', marginTop: '4px' }}>Lesion affected-area calculation coupled with an ICAR/FAO verified rule engine.</div>
          </div>
        </div>

        <h4 style={{ fontSize: '0.98rem', fontWeight: 700, marginTop: '22px', marginBottom: '10px', color: '#172333' }}>
          📊 Full-Dataset Audit & Test Set Benchmark
        </h4>
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: '12px', marginBottom: '18px' }}>
          <div style={{ background: '#F8FAFC', padding: '12px', borderRadius: '10px', border: '1px solid #E2E8F0', textAlign: 'center' }}>
            <div style={{ fontSize: '1.25rem', fontWeight: 800, color: '#10B981' }}>94.29%</div>
            <div style={{ fontSize: '0.74rem', color: '#64748B', marginTop: '2px' }}>Test Accuracy</div>
          </div>
          <div style={{ background: '#F8FAFC', padding: '12px', borderRadius: '10px', border: '1px solid #E2E8F0', textAlign: 'center' }}>
            <div style={{ fontSize: '1.25rem', fontWeight: 800, color: '#3B82F6' }}>91.63%</div>
            <div style={{ fontSize: '0.74rem', color: '#64748B', marginTop: '2px' }}>Macro F1-Score</div>
          </div>
          <div style={{ background: '#F8FAFC', padding: '12px', borderRadius: '10px', border: '1px solid #E2E8F0', textAlign: 'center' }}>
            <div style={{ fontSize: '1.25rem', fontWeight: 800, color: '#8B5CF6' }}>95.00%</div>
            <div style={{ fontSize: '0.74rem', color: '#64748B', marginTop: '2px' }}>Macro Recall</div>
          </div>
          <div style={{ background: '#F8FAFC', padding: '12px', borderRadius: '10px', border: '1px solid #E2E8F0', textAlign: 'center' }}>
            <div style={{ fontSize: '1.25rem', fontWeight: 800, color: '#EC4899' }}>22,773</div>
            <div style={{ fontSize: '0.74rem', color: '#64748B', marginTop: '2px' }}>Unique Images</div>
          </div>
        </div>

        <div style={{ fontSize: '0.84rem', color: '#475569', lineHeight: 1.6, marginBottom: '16px' }}>
          <strong>Zero-Leakage Partition:</strong> 22,787 original images $\to$ 14 SHA-256 duplicate files removed $\to$ 22,773 unique images across 15 classes. Partitioned into <strong>15,941 training (70%)</strong>, <strong>3,416 validation (15%)</strong>, and <strong>3,416 untouched test (15%)</strong> images with zero hash overlap between splits.
        </div>

        <h4 style={{ fontSize: '0.95rem', fontWeight: 700, marginTop: '20px', marginBottom: '8px' }}>
          Backend REST API Specifications
        </h4>
        <div style={{ background: '#F8FAFC', padding: '14px', borderRadius: '10px', fontSize: '0.82rem', fontFamily: 'monospace', color: '#334155', border: '1px solid #E2E8F0' }}>
          GET  /health           - System health and loaded weights verification<br />
          POST /analyze          - End-to-end atomic analysis (inference + Grad-CAM + severity + treatment)<br />
          POST /download-report  - High-resolution agronomic PDF report generation
        </div>

        <h4 style={{ fontSize: '0.95rem', fontWeight: 700, marginTop: '20px', marginBottom: '8px', color: '#991B1B' }}>
          ⚠️ Decision-Support Scope &amp; Real-World Limitations
        </h4>
        <div style={{ background: '#FEF2F2', padding: '14px', borderRadius: '10px', fontSize: '0.82rem', color: '#991B1B', border: '1px solid #FECACA', lineHeight: 1.55 }}>
          <strong>Decision-Support Prototype:</strong> This application is an explainable plant-disease screening and educational decision-support system for tomato, potato, and bell pepper — not a laboratory diagnosis or autonomous pesticide prescription.<br />
          <strong>Controlled Dataset Limitations:</strong> Trained on PlantVillage laboratory photographs with uniform neutral backgrounds. External field performance may differ on complex backgrounds, overlapping foliage, or outdoor lighting. Minority classes (such as Potato healthy and Tomato mosaic virus) have smaller representation and require careful manual verification.<br />
          <strong>Pesticide Safety &amp; IPM:</strong> Chemical recommendations require local label and registration verification (e.g. CIB/RC, EPA). Cultural, sanitation, and biological controls are prioritized as primary management practices.
        </div>
      </div>
    </div>
  );
};
