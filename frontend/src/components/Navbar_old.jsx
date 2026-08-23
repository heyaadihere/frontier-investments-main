import React, { useState, useEffect } from 'react';
import { Link, useLocation } from 'react-router-dom';
import { Menu, X, ChevronDown, Phone } from 'lucide-react';

const Navbar = () => {
  const [isOpen, setIsOpen] = useState(false);
  const [scrolled, setScrolled] = useState(false);
  const [servicesOpen, setServicesOpen] = useState(false);
  const location = useLocation();

  useEffect(() => {
    const handleScroll = () => {
      setScrolled(window.scrollY > 20);
    };
    window.addEventListener('scroll', handleScroll);
    return () => window.removeEventListener('scroll', handleScroll);
  }, []);

  const [mutualFundsOpen, setMutualFundsOpen] = useState(false);
  const [researchOpen, setResearchOpen] = useState(false);
  const [calculatorsOpen, setCalculatorsOpen] = useState(false);

  const serviceLinks = [
    { name: 'Wealth Builder', path: '/wealth-builder' },
    { name: 'Goal Planner', path: '/goal-planner' },
    { name: 'Insurance Plans', path: '/insurance' },
    { name: 'Retirement Goals', path: '/retirement' },
    { name: 'Tax Optimization', path: '/tax-optimization' },
    { name: 'NRI Connect', path: '/nri' },
  ];

  const mutualFundsLinks = [
    { name: 'Overview', path: '/mutual-funds' },
    { name: 'Equity Funds', path: '/mutual-funds#equity' },
    { name: 'Debt Funds', path: '/mutual-funds#debt' },
    { name: 'Hybrid Schemes', path: '/mutual-funds#hybrid' },
    { name: 'SIF', path: '/mutual-funds#sif' },
    { name: 'Loan Against MF', path: '/mutual-funds#loan' },
  ];

  const researchLinks = [
    { name: 'Scheme Performance', path: '/scheme-performance' },
    { name: 'Risk Metrics', path: '/risk-metrics' },
    { name: 'Scheme Trends', path: '/scheme-trends' },
    { name: 'Scheme Comparison', path: '/scheme-comparison' },
    { name: 'Live SIP Analysis', path: '/live-sip-analysis' },
    { name: 'Live SWP Analysis', path: '/live-swp-analysis' },
    { name: 'NAV Tracker', path: '/nav-tracker' },
  ];

  const calculatorLinks = [
    { name: 'Goal Planning', path: '/calculators/goal-planning' },
    { name: 'Financial Planning', path: '/calculators/financial-planning' },
    { name: 'Crorepati Calculator', path: '/calculators/crorepati' },
    { name: 'SIP vs EMI', path: '/calculators/sip-emi' },
    { name: 'Emergency Planning', path: '/calculators/emergency' },
  ];

  const navLinks = [
    { name: 'Mutual Funds', path: '/mutual-funds', hasDropdown: true, dropdownKey: 'mutualFunds' },
    { name: 'Services', path: '/services', hasDropdown: true, dropdownKey: 'services' },
    { name: 'Research Tools', path: '/research', hasDropdown: true, dropdownKey: 'research' },
    { name: 'Calculators', path: '/calculators', hasDropdown: true, dropdownKey: 'calculators' },
  ];

  return (
    <nav
      className={`fixed top-0 left-0 right-0 z-50 transition-all duration-500 ${
        scrolled
          ? 'bg-black/95 backdrop-blur-xl shadow-2xl py-3'
          : 'bg-transparent py-5'
      }`}
    >
      <div className="max-w-7xl mx-auto px-6 lg:px-8">
        <div className="flex items-center justify-between">
          {/* Logo */}
          <Link
            to="/"
            className="flex items-center group"
          >
            <img 
              src="https://customer-assets.emergentagent.com/job_frontier-invest/artifacts/gdkmwvzb_companyLogo-removebg-preview.png" 
              alt="Frontier Investments" 
              className="h-20 w-auto object-contain"
            />
          </Link>

          {/* Desktop Navigation */}
          <div className="hidden lg:flex items-center space-x-1">
            {navLinks.map((link) => (
              link.hasDropdown ? (
                <div
                  key={link.name}
                  className="relative"
                  onMouseEnter={() => setServicesOpen(true)}
                  onMouseLeave={() => setServicesOpen(false)}
                >
                  <Link
                    to={link.path}
                    className={`px-4 py-2 text-sm font-medium transition-all duration-300 rounded-lg flex items-center gap-1 ${
                      location.pathname === link.path || location.pathname.includes('wealth') || location.pathname.includes('goal') || location.pathname.includes('insurance') || location.pathname.includes('retirement') || location.pathname.includes('tax')
                        ? 'text-white bg-white/10'
                        : 'text-white/70 hover:text-white hover:bg-white/5'
                    }`}
                  >
                    {link.name}
                    <ChevronDown className={`w-4 h-4 transition-transform duration-300 ${servicesOpen ? 'rotate-180' : ''}`} />
                  </Link>
                  
                  {/* Dropdown Menu */}
                  <div
                    className={`absolute top-full left-0 mt-2 w-56 bg-black/95 backdrop-blur-xl rounded-xl border border-white/10 shadow-2xl overflow-hidden transition-all duration-300 ${
                      servicesOpen ? 'opacity-100 visible translate-y-0' : 'opacity-0 invisible -translate-y-2'
                    }`}
                  >
                    <div className="py-2">
                      {serviceLinks.map((service) => (
                        <Link
                          key={service.name}
                          to={service.path}
                          className="block px-4 py-2.5 text-sm text-white/70 hover:text-white hover:bg-white/10 transition-colors duration-200"
                        >
                          {service.name}
                        </Link>
                      ))}
                    </div>
                  </div>
                </div>
              ) : (
                <Link
                  key={link.name}
                  to={link.path}
                  className={`px-4 py-2 text-sm font-medium transition-all duration-300 rounded-lg ${
                    location.pathname === link.path
                      ? 'text-white bg-white/10'
                      : 'text-white/70 hover:text-white hover:bg-white/5'
                  }`}
                >
                  {link.name}
                </Link>
              )
            ))}
          </div>

          {/* CTA Buttons */}
          <div className="hidden lg:flex items-center space-x-4">
            <Link
              to="/contact"
              className="text-white/70 hover:text-white text-sm font-medium transition-colors duration-300"
            >
              Contact Us
            </Link>
            <Link
              to="/contact"
              className="group relative px-6 py-2.5 bg-white text-black text-sm font-medium rounded-full overflow-hidden transition-all duration-300 hover:shadow-[0_0_30px_rgba(255,255,255,0.3)]"
            >
              <span className="relative z-10 flex items-center gap-2">
                Get Started
                <svg
                  className="w-4 h-4 transform group-hover:translate-x-1 transition-transform duration-300"
                  fill="none"
                  stroke="currentColor"
                  viewBox="0 0 24 24"
                >
                  <path
                    strokeLinecap="round"
                    strokeLinejoin="round"
                    strokeWidth={2}
                    d="M17 8l4 4m0 0l-4 4m4-4H3"
                  />
                </svg>
              </span>
            </Link>
          </div>

          {/* Mobile Menu Button */}
          <button
            onClick={() => setIsOpen(!isOpen)}
            className="lg:hidden p-2 text-white hover:bg-white/10 rounded-lg transition-colors duration-300"
          >
            {isOpen ? <X size={24} /> : <Menu size={24} />}
          </button>
        </div>

        {/* Mobile Menu */}
        <div
          className={`lg:hidden overflow-hidden transition-all duration-500 ease-in-out ${
            isOpen ? 'max-h-[700px] opacity-100 mt-4' : 'max-h-0 opacity-0'
          }`}
        >
          <div className="bg-white/5 backdrop-blur-xl rounded-2xl p-4 space-y-2">
            {/* Services with sub-menu */}
            <div>
              <button
                onClick={() => setServicesOpen(!servicesOpen)}
                className="w-full flex items-center justify-between px-4 py-3 rounded-xl text-sm font-medium text-white/70 hover:bg-white/10 hover:text-white transition-all duration-300"
              >
                Services
                <ChevronDown className={`w-4 h-4 transition-transform duration-300 ${servicesOpen ? 'rotate-180' : ''}`} />
              </button>
              <div className={`overflow-hidden transition-all duration-300 ${servicesOpen ? 'max-h-[400px]' : 'max-h-0'}`}>
                <div className="pl-4 space-y-1 mt-2">
                  {serviceLinks.map((service) => (
                    <Link
                      key={service.name}
                      to={service.path}
                      onClick={() => setIsOpen(false)}
                      className="block px-4 py-2 rounded-lg text-sm text-white/60 hover:bg-white/10 hover:text-white transition-colors"
                    >
                      {service.name}
                    </Link>
                  ))}
                </div>
              </div>
            </div>
            
            <Link
              to="/team"
              onClick={() => setIsOpen(false)}
              className={`block px-4 py-3 rounded-xl text-sm font-medium transition-all duration-300 ${
                location.pathname === '/team'
                  ? 'bg-white text-black'
                  : 'text-white/70 hover:bg-white/10 hover:text-white'
              }`}
            >
              Our Team
            </Link>
            <Link
              to="/calculators"
              onClick={() => setIsOpen(false)}
              className={`block px-4 py-3 rounded-xl text-sm font-medium transition-all duration-300 ${
                location.pathname === '/calculators'
                  ? 'bg-white text-black'
                  : 'text-white/70 hover:bg-white/10 hover:text-white'
              }`}
            >
              Calculators
            </Link>
            <Link
              to="/nri"
              onClick={() => setIsOpen(false)}
              className={`block px-4 py-3 rounded-xl text-sm font-medium transition-all duration-300 ${
                location.pathname === '/nri'
                  ? 'bg-white text-black'
                  : 'text-white/70 hover:bg-white/10 hover:text-white'
              }`}
            >
              NRI Connect
            </Link>
            <Link
              to="/contact"
              onClick={() => setIsOpen(false)}
              className="block px-4 py-3 bg-white text-black rounded-xl text-sm font-medium text-center mt-4"
            >
              Get Started
            </Link>
          </div>
        </div>
      </div>
    </nav>
  );
};

export default Navbar;
