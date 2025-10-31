import React, { useEffect, useState } from 'react';
import './App.css';
import GallerySection from './components/GallerySection';
import { fetchGalleries } from './services/api';

function App() {
  const [galleries, setGalleries] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [showPreloader, setShowPreloader] = useState(true);
  const [activeSection, setActiveSection] = useState(0);
  const [headerScrolled, setHeaderScrolled] = useState(false);

  // Load galleries từ API
  useEffect(() => {
    const loadGalleries = async () => {
      try {
        const data = await fetchGalleries();
        setGalleries(data);
        setLoading(false);
        
        // Ẩn preloader sau 2 giây
        setTimeout(() => {
          setShowPreloader(false);
        }, 2000);
      } catch (err) {
        setError(err.message);
        setLoading(false);
        setShowPreloader(false);
      }
    };

    loadGalleries();
  }, []);

  // Theo dõi scroll để update active section và header
  useEffect(() => {
    const handleScroll = () => {
      // Header scroll effect
      if (window.scrollY > 100) {
        setHeaderScrolled(true);
      } else {
        setHeaderScrolled(false);
      }

      // Update active section
      const sections = document.querySelectorAll('.gallery-section');
      let currentSection = 0;
      
      sections.forEach((section, index) => {
        const rect = section.getBoundingClientRect();
        if (rect.top <= window.innerHeight / 2 && rect.bottom >= window.innerHeight / 2) {
          currentSection = index;
        }
      });
      
      setActiveSection(currentSection);
    };

    window.addEventListener('scroll', handleScroll);
    return () => window.removeEventListener('scroll', handleScroll);
  }, []);

  // Scroll to section
  const scrollToSection = (id) => {
    const element = document.getElementById(id);
    if (element) {
      element.scrollIntoView({ behavior: 'smooth' });
    }
  };

  const scrollToGalleries = () => {
    const firstGallery = galleries[0];
    if (firstGallery) {
      scrollToSection(firstGallery.id);
    }
  };

  if (showPreloader) {
    return (
      <div className={`preloader ${!loading && !error ? 'fade-out' : ''}`}>
        <div className="preloader-icon">🏛️</div>
        <div className="preloader-text">Đang dựng bảo tàng tiền tệ...</div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="error">
        <h2>❌ Lỗi kết nối</h2>
        <p>{error}</p>
        <p>Vui lòng kiểm tra xem backend đã chạy chưa (python app.py)</p>
      </div>
    );
  }

  return (
    <div className="App">
      {/* Header */}
      <header className={`museum-header ${headerScrolled ? 'scrolled' : ''}`}>
        <div className="header-content">
          <div className="logo">
            <span className="logo-icon">🏛️</span>
            Money Museum
          </div>
          <nav>
            <ul className="nav-menu">
              <li><a href="#hero">Trang chủ</a></li>
              {galleries.map((gallery) => (
                <li key={gallery.id}>
                  <a href={`#${gallery.id}`}>{gallery.era}</a>
                </li>
              ))}
              <li><a href="#future">Tương lai</a></li>
            </ul>
          </nav>
        </div>
      </header>

      {/* Timeline Navigation */}
      {galleries.length > 0 && (
        <div className="timeline-nav">
          {galleries.map((gallery, index) => (
            <div
              key={gallery.id}
              className={`timeline-dot ${activeSection === index ? 'active' : ''}`}
              onClick={() => scrollToSection(gallery.id)}
              data-era={gallery.era}
            />
          ))}
        </div>
      )}

      {/* Hero Section */}
      <section className="hero-section" id="hero">
        <div className="hero-content">
          <div className="hero-icon">🏛️</div>
          <h1 className="hero-title">Virtual Museum of Money</h1>
          <p className="hero-subtitle">
            Hành trình khám phá lịch sử phát triển của tiền tệ từ cổ đại đến hiện đại
          </p>
          <button className="hero-button" onClick={scrollToGalleries}>
            Bắt đầu hành trình
          </button>
        </div>
        <div className="scroll-indicator">
          <span>Cuộn xuống</span>
          <span>↓</span>
        </div>
      </section>

      {/* Gallery Sections */}
      {galleries.map((gallery, index) => (
        <GallerySection
          key={gallery.id}
          gallery={gallery}
          index={index}
        />
      ))}

      {/* Future Section */}
      <section className="future-section" id="future">
        <div className="future-content">
          <div className="future-icon">🚀</div>
          <h2 className="future-title">Tương lai của tiền tệ</h2>
          <p className="future-text">
            Tiền tệ đang chuyển mình mạnh mẽ vào kỷ nguyên số. Từ blockchain đến CBDC,
            từ DeFi đến Web3, chúng ta đang chứng kiến sự chuyển đổi lớn nhất trong
            lịch sử tiền tệ.
          </p>
          <p className="future-text">
            Tương lai sẽ là sự kết hợp giữa công nghệ phi tập trung và quản lý tập trung,
            giữa đổi mới và an toàn, giữa tự do tài chính và trách nhiệm xã hội.
          </p>
          
          <div className="future-highlights">
            <div className="highlight-item">
              <div className="highlight-icon">🔗</div>
              <div className="highlight-label">Blockchain</div>
            </div>
            <div className="highlight-item">
              <div className="highlight-icon">🏦</div>
              <div className="highlight-label">CBDC</div>
            </div>
            <div className="highlight-item">
              <div className="highlight-icon">🌐</div>
              <div className="highlight-label">DeFi</div>
            </div>
            <div className="highlight-item">
              <div className="highlight-icon">💎</div>
              <div className="highlight-label">NFT</div>
            </div>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="museum-footer">
        <p className="footer-text">
          © 2025 Virtual Museum of Money • Bảo tàng tiền tệ ảo
        </p>
      </footer>
    </div>
  );
}

export default App;
