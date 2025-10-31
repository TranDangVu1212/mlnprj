import React, { useEffect, useState } from 'react';

const GallerySection = ({ gallery, index }) => {
  const [isVisible, setIsVisible] = useState(false);
  const sectionRef = React.useRef(null);

  // Intersection Observer để phát hiện khi section xuất hiện
  useEffect(() => {
    const observer = new IntersectionObserver(
      ([entry]) => {
        if (entry.isIntersecting) {
          setIsVisible(true);
        }
      },
      {
        threshold: 0.3, // Kích hoạt khi 30% section hiển thị
        rootMargin: '0px'
      }
    );

    if (sectionRef.current) {
      observer.observe(sectionRef.current);
    }

    return () => {
      if (sectionRef.current) {
        observer.unobserve(sectionRef.current);
      }
    };
  }, []);

  // Màu accent dựa trên index
  const getAccentColor = (idx) => {
    const colors = ['#C9A552', '#C9A552', '#BFC5CA', '#1F4F7B', '#0F4C81'];
    return colors[idx % colors.length];
  };

  // Icon placeholder cho mỗi phòng
  const getIcon = (idx) => {
    const icons = ['🪙', '📜', '🏦', '💳', '₿'];
    return icons[idx % icons.length];
  };

  const accentColor = gallery.media?.accentColor || getAccentColor(index);
  const bgColor = gallery.media?.bgColor || '#0D1117';

  return (
    <section
      ref={sectionRef}
      className={`gallery-section ${isVisible ? 'visible' : ''}`}
      style={{
        background: `linear-gradient(135deg, ${bgColor} 0%, #0D1117 100%)`
      }}
      id={gallery.id}
    >
      <div className="gallery-container">
        {/* Content Column */}
        <div className="gallery-content">
          <div className="gallery-era" style={{ color: accentColor }}>
            {gallery.era}
          </div>
          
          <h2 className="gallery-title">{gallery.title}</h2>
          
          <div className="gallery-timeline" style={{ color: accentColor }}>
            📅 {gallery.timeline.start} — {gallery.timeline.end}
          </div>
          
          <p className="gallery-description">{gallery.description}</p>
          
          <div className="gallery-items">
            {gallery.items.map((item, idx) => (
              <div
                key={idx}
                className="gallery-item"
                style={{
                  borderLeftColor: accentColor,
                  animation: isVisible ? `fadeInUp 0.6s ease-out ${0.2 + idx * 0.1}s forwards` : 'none',
                  opacity: 0
                }}
              >
                <div className="item-name">{item.name}</div>
                <div className="item-origin" style={{ color: accentColor }}>
                  📍 {item.origin}
                </div>
                <div className="item-note">{item.note}</div>
              </div>
            ))}
          </div>
        </div>

        {/* Visual Column */}
        <div className="gallery-visual">
          <div
            className="visual-card"
            style={{
              background: `linear-gradient(135deg, ${bgColor}40 0%, rgba(255,255,255,0.03) 100%)`,
              borderColor: `${accentColor}40`
            }}
          >
            <div className="visual-placeholder" style={{ color: accentColor }}>
              {getIcon(index)}
            </div>
            <div
              className="visual-overlay"
              style={{
                background: `linear-gradient(135deg, transparent 0%, ${bgColor}cc 100%)`
              }}
            >
              <div className="overlay-text" style={{ color: accentColor }}>
                {gallery.era}
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
};

export default GallerySection;
