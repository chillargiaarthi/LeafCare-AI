import React from 'react';
import { Leaf, Home, ScanSearch, History, BookOpen, Info, Cpu } from 'lucide-react';

export const Sidebar = ({ activeTab, onSelectTab }) => {
  const navItems = [
    { id: 'home', label: 'Home', icon: Home },
    { id: 'analyze', label: 'Analyze', icon: ScanSearch },
    { id: 'treatment', label: 'Treatment Guide', icon: BookOpen },
    { id: 'about', label: 'About', icon: Info },
  ];

  return (
    <aside className="app-sidebar">
      <div className="brand-header">
        <div className="brand-logo-icon">
          <Leaf size={18} strokeWidth={2.4} />
        </div>
        <span className="brand-name">LeafCare AI</span>
      </div>

      <nav className="nav-links">
        {navItems.map((item) => {
          const Icon = item.icon;
          const isActive = activeTab === item.id;
          return (
            <button
              key={item.id}
              className={`nav-item ${isActive ? 'active' : ''}`}
              onClick={() => onSelectTab(item.id)}
            >
              <Icon size={18} strokeWidth={isActive ? 2.3 : 1.8} />
              <span>{item.label}</span>
            </button>
          );
        })}
      </nav>

      {/* Subtle bottom indicator badge */}
      <div style={{
        marginTop: 'auto',
        padding: '12px',
        backgroundColor: '#FDFBF7',
        borderRadius: '12px',
        border: '1px solid #EFEBE4',
        fontSize: '0.74rem',
        color: '#64748B'
      }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '6px', fontWeight: 600, color: '#172333', marginBottom: '4px' }}>
          <Cpu size={14} color="#FF9D9D" />
          <span>EfficientNet-B0</span>
        </div>
        <span>15 Classes · Grad-CAM</span>
      </div>
    </aside>
  );
};

export const Header = ({ backAction, backLabel, title }) => {
  return (
    <header className="top-header">
      <div className="header-left">
        {backAction && (
          <button className="btn-back" onClick={backAction}>
            <span>←</span>
            <span>{backLabel || 'Back to Upload'}</span>
          </button>
        )}
        {title && <span style={{ fontWeight: 600, fontSize: '0.95rem' }}>{title}</span>}
      </div>

      <div className="header-right">
        <div className="icon-sun" title="Light Theme Active">
          <span style={{ fontSize: '1rem' }}>☀️</span>
        </div>
        <div className="user-profile">
          <div className="user-avatar">U</div>
          <span className="user-name">User</span>
          <span style={{ fontSize: '0.75rem', color: '#94A3B8' }}>▼</span>
        </div>
      </div>
    </header>
  );
};
