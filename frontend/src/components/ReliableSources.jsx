import React from 'react';
import { ExternalLink } from 'lucide-react';

export const ReliableSources = ({ sources = [] }) => {
  if (!sources.length) {
    return (
      <div className="sources-empty">
        No checked references are available for this prediction yet. Consult a local agricultural expert.
      </div>
    );
  }

  const renderAvailabilityBadge = (avail) => {
    if (avail === 'Checked') {
      return (
        <span style={{
          backgroundColor: '#DCFCE7',
          color: '#166534',
          fontSize: '0.68rem',
          fontWeight: 700,
          padding: '2px 7px',
          borderRadius: '4px'
        }}>
          ✓ Checked Link
        </span>
      );
    }
    if (avail === 'Publisher blocked automated check') {
      return (
        <span style={{
          backgroundColor: '#FEF3C7',
          color: '#92400E',
          fontSize: '0.68rem',
          fontWeight: 600,
          padding: '2px 7px',
          borderRadius: '4px'
        }}>
          Publisher blocked bot check
        </span>
      );
    }
    if (avail === 'Unavailable') {
      return (
        <span style={{
          backgroundColor: '#FEE2E2',
          color: '#991B1B',
          fontSize: '0.68rem',
          fontWeight: 600,
          padding: '2px 7px',
          borderRadius: '4px'
        }}>
          Unavailable
        </span>
      );
    }
    return (
      <span style={{
        backgroundColor: '#F1F5F9',
        color: '#475569',
        fontSize: '0.68rem',
        fontWeight: 600,
        padding: '2px 7px',
        borderRadius: '4px'
      }}>
        Agricultural Reference
      </span>
    );
  };

  return (
    <div className="sources-list">
      {sources.slice(0, 2).map((source, index) => {
        const title = source.title || source.name || 'Agricultural reference';
        const linkTitle = `Open ${title} directly`;
        let hostname = '';
        let pathname = '';
        try {
          const parsedUrl = new URL(source.url);
          hostname = parsedUrl.hostname.replace(/^www\./, '');
          pathname = parsedUrl.pathname === '/' ? '' : parsedUrl.pathname;
        } catch {
          hostname = source.url;
        }
        return (
          <article key={`${source.url}-${index}`} className="source-item">
            <a href={source.url} target="_blank" rel="noopener noreferrer" className="source-icon-link" title={linkTitle}>
              🏛️
            </a>
            <div className="source-content">
              <a href={source.url} target="_blank" rel="noopener noreferrer" className="source-title" title={linkTitle}>
                {title}
              </a>
              {source.description && <p className="source-description">{source.description}</p>}
              <a href={source.url} target="_blank" rel="noopener noreferrer" className="source-url" title={source.url}>
                {hostname}{pathname}
              </a>
              <div className="source-meta-row" style={{ display: 'flex', flexWrap: 'wrap', alignItems: 'center', gap: '8px' }}>
                <span className="source-type">{source.type || 'Agricultural Guidance'}</span>
                {source.publisher && <span className="source-publisher">{source.publisher}</span>}
                {renderAvailabilityBadge(source.availability)}
                <a href={source.url} target="_blank" rel="noopener noreferrer" className="source-link" title={linkTitle}>
                  Read original source ↗
                </a>
              </div>
            </div>
            <a href={source.url} target="_blank" rel="noopener noreferrer" className="source-external-link" title={linkTitle}>
              <ExternalLink size={14} />
            </a>
          </article>
        );
      })}
    </div>
  );
};
