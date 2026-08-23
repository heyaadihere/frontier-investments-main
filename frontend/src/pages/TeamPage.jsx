import React, { useState } from 'react';
import Navbar from '../components/Navbar';
import Footer from '../components/Footer';
import { team, clientPartners } from '../data/mockData';
import { Linkedin, Twitter, ArrowRight, ChevronLeft, ChevronRight } from 'lucide-react';
import { Link } from 'react-router-dom';

const TeamPage = () => {
  const [activePartner, setActivePartner] = useState(0);

  const extendedTeam = [
    ...team,
    {
      id: 4,
      name: "Meera Padmanabhan",
      role: "Head of Operations",
      description: "Operations excellence specialist",
      image: "https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?w=400&h=400&fit=crop&crop=face"
    },
    {
      id: 5,
      name: "Karthik Sundaram",
      role: "Senior Portfolio Manager",
      description: "Equity & debt specialist",
      image: "https://images.unsplash.com/photo-1642364861013-2c33f2dcfbcf?w=400&h=400&fit=crop&crop=face"
    },
    {
      id: 6,
      name: "Anita Deshmukh",
      role: "Client Relations Head",
      description: "Customer experience expert",
      image: "https://images.unsplash.com/photo-1573497019940-1c28c88b4f3e?w=400&h=400&fit=crop&crop=face"
    }
  ];

  const nextPartner = () => {
    setActivePartner((prev) => (prev + 1) % clientPartners.length);
  };

  const prevPartner = () => {
    setActivePartner((prev) => (prev - 1 + clientPartners.length) % clientPartners.length);
  };

  return (
    <div className="min-h-screen bg-black">
      <Navbar />
      
      {/* Hero Section */}
      <section className="pt-32 pb-20 relative overflow-hidden">
        <div className="absolute inset-0">
          <div className="absolute top-1/4 right-1/4 w-96 h-96 bg-white/5 rounded-full blur-3xl" />
        </div>

        <div className="max-w-7xl mx-auto px-6 lg:px-8 relative z-10">
          <div className="max-w-3xl">
            <span className="text-white/40 text-sm uppercase tracking-widest mb-4 block">OUR TEAM</span>
            <h1 className="text-5xl lg:text-7xl font-bold text-white mb-6">
              Meet our team
              <br />
              <span className="text-transparent bg-clip-text bg-gradient-to-r from-white to-white/60">
                of experts
              </span>
            </h1>
            <p className="text-xl text-white/60 leading-relaxed">
              Backed by decades of experience in wealth management, our team is 
              dedicated to helping you achieve your financial aspirations.
            </p>
          </div>
        </div>
      </section>

      {/* Leadership Team */}
      <section className="py-20 bg-gray-50">
        <div className="max-w-7xl mx-auto px-6 lg:px-8">
          <h2 className="text-3xl font-bold text-black mb-12">Leadership Team</h2>
          <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-8">
            {extendedTeam.map((member, index) => (
              <div
                key={member.id}
                className="group relative rounded-3xl overflow-hidden bg-white shadow-lg hover:shadow-2xl transition-all duration-500"
              >
                <div className="relative h-80 overflow-hidden">
                  <img
                    src={member.image}
                    alt={member.name}
                    className="w-full h-full object-cover transform transition-transform duration-700 group-hover:scale-110"
                  />
                  <div className="absolute inset-0 bg-gradient-to-t from-black/80 via-black/20 to-transparent" />
                  
                  {/* Social Links */}
                  <div className="absolute top-4 right-4 flex gap-2 opacity-0 group-hover:opacity-100 transition-opacity duration-300">
                    <a href="#" className="p-2 bg-white/20 backdrop-blur-sm rounded-full hover:bg-white/30 transition-colors">
                      <Linkedin className="w-4 h-4 text-white" />
                    </a>
                    <a href="#" className="p-2 bg-white/20 backdrop-blur-sm rounded-full hover:bg-white/30 transition-colors">
                      <Twitter className="w-4 h-4 text-white" />
                    </a>
                  </div>

                  <div className="absolute bottom-6 left-6">
                    <h3 className="text-xl font-bold text-white">{member.name}</h3>
                    <p className="text-white/80 text-sm">{member.role}</p>
                    <p className="text-white/60 text-xs mt-1">{member.description}</p>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Client Partners Section */}
      <section className="py-20 bg-white">
        <div className="max-w-7xl mx-auto px-6 lg:px-8">
          <div className="text-center mb-16">
            <h2 className="text-3xl lg:text-4xl font-bold text-black mb-4">
              Dedicated Client Partners
            </h2>
            <p className="text-gray-500 max-w-2xl mx-auto">
              Your personal wealth advisors who understand your goals and craft 
              tailored solutions for your financial success.
            </p>
          </div>

          <div className="relative">
            <div className="overflow-hidden">
              <div
                className="flex transition-transform duration-700 ease-out"
                style={{ transform: `translateX(-${activePartner * 100}%)` }}
              >
                {clientPartners.map((partner) => (
                  <div key={partner.id} className="w-full flex-shrink-0 px-4">
                    <div className="grid lg:grid-cols-2 gap-12 items-center">
                      <div className="relative">
                        <img
                          src={partner.image}
                          alt={partner.name}
                          className="w-full aspect-[4/5] object-cover rounded-3xl"
                        />
                        <div className="absolute bottom-6 left-6 bg-white/95 backdrop-blur-sm rounded-2xl p-4 shadow-lg">
                          <h3 className="text-xl font-bold text-black">{partner.name}</h3>
                          <p className="text-gray-500">{partner.role}</p>
                        </div>
                      </div>
                      <div>
                        <h4 className="text-lg font-semibold text-gray-400 uppercase tracking-wider mb-6">
                          Managing portfolio for
                        </h4>
                        <div className="space-y-4">
                          {partner.clients.map((client, idx) => (
                            <div
                              key={idx}
                              className="p-5 bg-gray-50 rounded-2xl border border-gray-100"
                            >
                              <p className="text-gray-700 font-medium">{client}</p>
                            </div>
                          ))}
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
                className="p-3 bg-gray-100 rounded-full hover:bg-gray-200 transition-colors"
              >
                <ChevronLeft className="w-5 h-5 text-gray-600" />
              </button>
              <div className="flex items-center gap-2">
                {clientPartners.map((_, idx) => (
                  <button
                    key={idx}
                    onClick={() => setActivePartner(idx)}
                    className={`h-2 rounded-full transition-all duration-500 ${
                      idx === activePartner ? 'w-8 bg-black' : 'w-2 bg-gray-300'
                    }`}
                  />
                ))}
              </div>
              <button
                onClick={nextPartner}
                className="p-3 bg-gray-100 rounded-full hover:bg-gray-200 transition-colors"
              >
                <ChevronRight className="w-5 h-5 text-gray-600" />
              </button>
            </div>
          </div>
        </div>
      </section>

      {/* Join Us CTA */}
      <section className="py-20 bg-black">
        <div className="max-w-4xl mx-auto px-6 lg:px-8 text-center">
          <h2 className="text-3xl lg:text-4xl font-bold text-white mb-6">
            Want to join our team?
          </h2>
          <p className="text-white/60 mb-10">
            We're always looking for talented individuals passionate about finance.
          </p>
          <Link
            to="/contact"
            className="inline-flex items-center gap-3 px-8 py-4 bg-white text-black font-semibold rounded-full hover:shadow-[0_0_40px_rgba(255,255,255,0.3)] transition-all duration-500 group"
          >
            View Careers
            <ArrowRight className="w-5 h-5 group-hover:translate-x-1 transition-transform duration-300" />
          </Link>
        </div>
      </section>

      <Footer />
    </div>
  );
};

export default TeamPage;
