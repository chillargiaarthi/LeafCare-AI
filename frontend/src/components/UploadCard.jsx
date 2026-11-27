import React, { useRef, useState } from 'react';
import { UploadCloud } from 'lucide-react';
import { CROP_METADATA } from '../data/knowledgeBase';

export const UploadCard = ({ onImageSelected }) => {
  const fileInputRef = useRef(null);
  const [isDragging, setIsDragging] = useState(false);
  const [fileError, setFileError] = useState('');

  const handleDragOver = (e) => {
    e.preventDefault();
    setIsDragging(true);
  };

  const handleDragLeave = () => {
    setIsDragging(false);
  };

  const handleDrop = (e) => {
    e.preventDefault();
    setIsDragging(false);
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      processFile(e.dataTransfer.files[0]);
    }
  };

  const handleFileChange = (e) => {
    if (e.target.files && e.target.files[0]) {
      processFile(e.target.files[0]);
    }
  };

  const processFile = (file) => {
    setFileError('');
    // 10 MB strict validation check
    const maxSizeBytes = 10 * 1024 * 1024;
    if (file.size > maxSizeBytes) {
      setFileError(`File size (${(file.size / (1024 * 1024)).toFixed(1)} MB) exceeds maximum allowed limit of 10 MB.`);
      return;
    }

    const validTypes = ['image/jpeg', 'image/jpg', 'image/png'];
    if (!validTypes.includes(file.type.toLowerCase())) {
      setFileError('Invalid image format. Supported formats are JPG, JPEG, and PNG.');
      return;
    }

    onImageSelected({ file, name: file.name });
  };

  const loadSamplePreset = async (imgPath, sampleName) => {
    try {
      const resp = await fetch(imgPath);
      const blob = await resp.blob();
      const file = new File([blob], sampleName, { type: 'image/jpeg' });
      onImageSelected({ file, name: sampleName });
    } catch (err) {
      console.error("Could not load sample image:", err);
    }
  };

  return (
    <div>
      <div className="hero-section">
        <h1 className="page-heading">Plant Leaf Disease Screening &amp; Decision Support</h1>
        <p className="page-subheading" style={{ maxWidth: '680px', margin: '0 auto 22px auto', lineHeight: 1.5 }}>
          An explainable plant-disease screening and educational decision-support system for tomato, potato, and bell pepper
        </p>

        {/* Feature Indicators */}
        <div className="feature-indicators">
          <div className="feature-pill">
            <div className="feature-pill-icon" style={{ backgroundColor: '#EEF8CD', color: '#557A18' }}>
              <span>🌱</span>
            </div>
            <div style={{ textAlign: 'left' }}>
              <div className="feature-pill-title">3 Crops</div>
              <div className="feature-pill-desc">Tomato, Potato, Bell Pepper</div>
            </div>
          </div>

          <div className="feature-pill">
            <div className="feature-pill-icon" style={{ backgroundColor: '#FFC5AA', color: '#BD461A' }}>
              <span>🔬</span>
            </div>
            <div style={{ textAlign: 'left' }}>
              <div className="feature-pill-title">15 Disease Classes</div>
              <div className="feature-pill-desc">Calibrated screening model</div>
            </div>
          </div>

          <div className="feature-pill">
            <div className="feature-pill-icon" style={{ backgroundColor: '#BBF1D2', color: '#1B6A42' }}>
              <span>🛡️</span>
            </div>
            <div style={{ textAlign: 'left' }}>
              <div className="feature-pill-title">Explainable AI</div>
              <div className="feature-pill-desc">Grad-CAM XAI + Safe IPM Guidance</div>
            </div>
          </div>
        </div>
      </div>

      {fileError && (
        <div style={{
          maxWidth: '680px',
          margin: '0 auto 16px auto',
          padding: '12px 18px',
          backgroundColor: '#FEE2E2',
          border: '1px solid #FCA5A5',
          borderRadius: '12px',
          color: '#991B1B',
          fontSize: '0.86rem',
          textAlign: 'center'
        }}>
          ⚠️ {fileError}
        </div>
      )}

      {/* Main Upload Dropzone */}
      <div
        className={`upload-dropzone ${isDragging ? 'dragging' : ''}`}
        tabIndex={0}
        role="button"
        aria-label="Upload leaf image for disease screening"
        onKeyDown={(e) => {
          if (e.key === 'Enter' || e.key === ' ') {
            e.preventDefault();
            fileInputRef.current?.click();
          }
        }}
        onDragOver={handleDragOver}
        onDragLeave={handleDragLeave}
        onDrop={handleDrop}
        onClick={() => fileInputRef.current?.click()}
      >
        <input
          type="file"
          ref={fileInputRef}
          onChange={handleFileChange}
          accept="image/png, image/jpeg, image/jpg"
          style={{ display: 'none' }}
        />

        <div className="upload-cloud-icon">
          <UploadCloud size={30} strokeWidth={2.2} />
        </div>

        <div className="upload-text-primary">Drag & drop a leaf image here</div>
        <div className="upload-text-secondary">or click to browse</div>

        <button
          type="button"
          className="btn-coral"
          onClick={(e) => {
            e.stopPropagation();
            fileInputRef.current?.click();
          }}
        >
          Choose Image
        </button>

        <div className="upload-specs">
          Supported formats: JPG, JPEG, PNG • Max size: 10MB (Validated)
        </div>
      </div>

      {/* Supported Crops Showcase */}
      <div style={{ textAlign: 'center', marginBottom: '28px' }}>
        <div className="crops-section-title">Supported Crops</div>
        <div className="crops-grid">
          {CROP_METADATA.map((c) => (
            <div key={c.crop} className="crop-card">
              <span className="crop-emoji">{c.icon}</span>
              <div style={{ textAlign: 'left' }}>
                <div className="crop-info-title">{c.crop}</div>
                <div className="crop-info-sub">{c.classesCount}</div>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Quick Test Samples */}
      <div className="sample-picker-bar">
        <span style={{ fontSize: '0.8rem', color: '#94A3B8', fontWeight: 600 }}>
          💡 Test real specimens with model:
        </span>
        <button
          className="sample-chip"
          onClick={() => loadSamplePreset('/sample_images/tomato_early_blight_leaf.jpg', 'tomato_leaf.jpg')}
        >
          <span>🍅</span> Tomato Early Blight
        </button>
        <button
          className="sample-chip"
          onClick={() => loadSamplePreset('/sample_images/sample_leaf.jpg', 'potato_leaf.jpg')}
        >
          <span>🥔</span> Potato Leaf
        </button>
      </div>
    </div>
  );
};
