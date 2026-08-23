import React, { useRef, useState, useEffect } from 'react';
import { clientPartners } from '../data/mockData';
import { ChevronLeft, ChevronRight, Users } from 'lucide-react';

const ClientPartnersSection = () => {
  const [isVisible, setIsVisible] = useState(false);
  const [activePartner, setActivePartner] = useState(0);
  const sectionRef = useRef(null);

  useEffect(() => {
    const observer = new IntersectionObserver(
      ([entry]) => {
        if (entry.isIntersecting) {
          setIsVisible(true);
        }
      },
      { threshold: 0.1 }
    );

    if (sectionRef.current) {
      observer.observe(sectionRef.current);
    }

    return () => observer.disconnect();
  }, []);

  const nextPartner = () => {
    setActivePartner((prev) => (prev + 1) % clientPartners.length);
  };

  const prevPartner = () => {
    setActivePartner((prev) => (prev - 1 + clientPartners.length) % clientPartners.length);
  };

  return (
    <section ref={sectionRef} className="py-32 bg-white relative overflow-hidden">
      <div className="max-w-7xl mx-auto px-6 lg:px-8 relative z-10">
        <div className={`text-center mb-16 transform transition-all duration-1000 ${
          isVisible ? 'translate-y-0 opacity-100' : 'translate-y-10 opacity-0'
        }`}>
          <span className="text-gray-400 text-sm uppercase tracking-widest mb-4 block">CLIENT PARTNERS</span>
          <h2 className="text-4xl lg:text-5xl font-bold text-black mb-4">
            Dedicated client partners
            <br />
            <span className="text-transparent bg-clip-text bg-gradient-to-r from-gray-600 to-black">
              you can trust
            </span>
          </h2>
          <div className="flex justify-center gap-8 mt-8">
            <div className="text-center">
              <Users className="w-6 h-6 text-gray-400 mx-auto mb-2" />
              <p className="text-gray-500 text-sm">Understand your goals better</p>
            </div>
            <div className="text-center">
              <svg className="w-6 h-6 text-gray-400 mx-auto mb-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M11 4a2 2 0 114 0v1a1 1 0 001 1h3a1 1 0 011 1v3a1 1 0 01-1 1h-1a2 2 0 100 4h1a1 1 0 011 1v3a1 1 0 01-1 1h-3a1 1 0 01-1-1v-1a2 2 0 10-4 0v1a1 1 0 01-1 1H7a1 1 0 01-1-1v-3a1 1 0 00-1-1H4a2 2 0 110-4h1a1 1 0 001-1V7a1 1 0 011-1h3a1 1 0 001-1V4z" />
              </svg>
              <p className="text-gray-500 text-sm">Craft solutions to your needs</p>
            </div>
            <div className="text-center">
              <svg className="w-6 h-6 text-gray-400 mx-auto mb-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 17h5l-1.405-1.405A2.032 2.032 0 0118 14.158V11a6.002 6.002 0 00-4-5.659V5a2 2 0 10-4 0v.341C7.67 6.165 6 8.388 6 11v3.159c0 .538-.214 1.055-.595 1.436L4 17h5m6 0v1a3 3 0 11-6 0v-1m6 0H9" />
              </svg>
              <p className="text-gray-500 text-sm">Keep you updated at all times</p>
            </div>
          </div>
        </div>

        {/* Client Partner Cards Slider */}
        <div className={`relative transform transition-all duration-1000 delay-300 ${
          isVisible ? 'translate-y-0 opacity-100' : 'translate-y-10 opacity-0'
        }`}>
          <div className="overflow-hidden">
            <div
              className="flex transition-transform duration-700 ease-out"
              style={{ transform: `translateX(-${activePartner * 100}%)` }}
            >
              {clientPartners.map((partner, index) => (
                <div
                  key={partner.id}
                  className="w-full flex-shrink-0 px-4"
                >
                  <div className="grid lg:grid-cols-2 gap-8 items-center">
                    {/* Image Side */}
                    <div className="relative">
                      <div className="relative overflow-hidden rounded-3xl">
                        <img
                          src={partner.image}
                          alt={partner.name}
                          className="w-full aspect-[4/5] object-cover"
                        />
                        <div className="absolute inset-0 bg-gradient-to-t from-black/60 via-transparent to-transparent" />
                        <div className="absolute bottom-6 left-6">
                          <h3 className="text-2xl font-bold text-white">{partner.name}</h3>
                          <p className="text-white/80">{partner.role}</p>
                        </div>
                      </div>
                    </div>

                    {/* Content Side */}
                    <div className="space-y-8">
                      <div>
                        <h4 className="text-lg font-semibold text-gray-400 uppercase tracking-wider mb-6">
                          Managing portfolio for
                        </h4>
                        <div className="space-y-4">
                          {partner.clients.map((client, idx) => (
                            <div
                              key={idx}
                              className="p-5 bg-gray-50 rounded-2xl border border-gray-100 hover:bg-gray-100 transition-colors duration-300"
                            >
                              <p className="text-gray-700 font-medium">{client}</p>
                            </div>
                          ))}
                        </div>
                      </div>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Navigation */}
          <div className="flex items-center justify-center gap-4 mt-12">
            <button
              onClick={prevPartner}
              className="p-3 bg-gray-100 rounded-full hover:bg-gray-200 transition-colors duration-300"
            >
              <ChevronLeft className="w-5 h-5 text-gray-600" />
            </button>
            <div className="flex items-center gap-2">
              {clientPartners.map((_, idx) => (
                <button
                  key={idx}
                  onClick={() => setActivePartner(idx)}
                  className={`h-2 rounded-full transition-all duration-500 ${
                    idx === activePartner
                      ? 'w-8 bg-black'
                      : 'w-2 bg-gray-300 hover:bg-gray-400'
                  }`}
                />
              ))}
            </div>
            <button
              onClick={nextPartner}
              className="p-3 bg-gray-100 rounded-full hover:bg-gray-200 transition-colors duration-300"
            >
              <ChevronRight className="w-5 h-5 text-gray-600" />
            </button>
          </div>
        </div>
      </div>
    </section>
  );
};

export default ClientPartnersSection;
