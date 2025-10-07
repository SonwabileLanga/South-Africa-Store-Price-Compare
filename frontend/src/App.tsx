import React, { useState } from 'react';
import Layout from './components/Layout';
import HomePage from './pages/HomePage';
import SearchPage from './pages/SearchPage';
import ComparePage from './pages/ComparePage';
import DealsPage from './pages/DealsPage';
import AboutPage from './pages/AboutPage';

type Page = 'home' | 'search' | 'compare' | 'deals' | 'about';

function App() {
  const [currentPage, setCurrentPage] = useState<Page>('home');

  const renderPage = () => {
    switch (currentPage) {
      case 'home':
        return <HomePage />;
      case 'search':
        return <SearchPage />;
      case 'compare':
        return <ComparePage />;
      case 'deals':
        return <DealsPage />;
      case 'about':
        return <AboutPage />;
      default:
        return <HomePage />;
    }
  };

  return (
    <Layout currentPage={currentPage} setCurrentPage={setCurrentPage}>
      {renderPage()}
    </Layout>
  );
}

export default App;
