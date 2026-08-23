import React, { useState } from 'react';
import Navbar from '../components/Navbar';
import Footer from '../components/Footer';
import { nriServices, nriFAQs } from '../data/mockData';
import { Check, Globe, FileText, Calculator, Briefcase, ArrowRight, Shield, Users, Building, ChevronDown } from 'lucide-react';
import { Link } from 'react-router-dom';

const NRIPage = () => {
  const [openFAQ, setOpenFAQ] = useState(null);

  const detailedServices = [
    {
      ...nriServices[0],
      icon: FileText,
      features: nriServices[0].features
    },
    {
      ...nriServices[1],
      icon: Calculator,
      features: nriServices[1].features
    },
    {
      ...nriServices[2],
      icon: Shield,
      features: nriServices[2].features
    },
    {
      ...nriServices[3],
      icon: Users,
      features: nriServices[3].features
    }
  ];

  return (
    <div className="min-h-screen bg-black">
      <Navbar />
      
      {/* Hero Section */}
      <section className="pt-32 pb-20 relative overflow-hidden">
        <div className="absolute inset-0">
          <div className="absolute top-1/4 left-1/4 w-96 h-96 bg-violet-500/10 rounded-full blur-3xl" />
          <div className="absolute bottom-1/4 right-1/4 w-96 h-96 bg-purple-500/10 rounded-full blur-3xl" />
        </div>

        {/* Decorative Globe */}
        <div className="absolute right-0 top-1/2 transform -translate-y-1/2 w-[600px] h-[600px] opacity-10">
          <div className="absolute inset-0 border-2 border-white/20 rounded-full animate-spin" style={{ animationDuration: '30s' }} />
          <div className="absolute inset-8 border border-white/10 rounded-full animate-spin" style={{ animationDuration: '25s', animationDirection: 'reverse' }} />
          <div className="absolute inset-16 border border-white/5 rounded-full animate-spin" style={{ animationDuration: '20s' }} />
        </div>

        <div className="max-w-7xl mx-auto px-6 lg:px-8 relative z-10">
          <div className="grid lg:grid-cols-2 gap-16 items-center">
            <div>
              <div className="inline-flex items-center gap-2 px-4 py-2 bg-white/5 rounded-full border border-white/10 mb-6">
                <Globe className="w-4 h-4 text-violet-400" />
                <span className="text-white/60 text-sm">NRI Services</span>
              </div>

              <h1 className="text-5xl lg:text-7xl font-bold text-white mb-6">
                NRI Connect
              </h1>

              <p className="text-xl text-white/60 leading-relaxed mb-8">
                At Frontier Investments, we understand the unique financial needs of
                Non-Resident Indians. Our dedicated NRI services are designed to offer
                end-to-end solutions that ensure compliance, growth, and peace of mind.
              </p>

              <Link
                to="/contact"
                className="inline-flex items-center gap-3 px-8 py-4 bg-white text-black font-semibold rounded-full hover:shadow-[0_0_40px_rgba(255,255,255,0.3)] transition-all duration-500 group"
              >
                Get Started
                <ArrowRight className="w-5 h-5 group-hover:translate-x-1 transition-transform duration-300" />
              </Link>
            </div>

            <div className="relative">
              <img
                src="https://images.unsplash.com/photo-1556761175-5973dc0f32e7?w=800&h=600&fit=crop"
                alt="NRI Services"
                className="rounded-3xl shadow-2xl"
              />
              {/* Floating Cards */}
              <div className="absolute -left-8 top-1/4 p-4 bg-white rounded-2xl shadow-xl">
                <div className="flex items-center gap-3">
                  <div className="p-2 bg-emerald-100 rounded-lg">
                    <FileText className="w-5 h-5 text-emerald-600" />
                  </div>
                  <div>
                    <p className="text-xs text-gray-500">DTAA Benefits</p>
                    <p className="font-bold text-gray-800">Maximized</p>
                  </div>
                </div>
              </div>

              <div className="absolute -right-8 bottom-1/4 p-4 bg-white rounded-2xl shadow-xl">
                <div className="flex items-center gap-3">
                  <div className="p-2 bg-purple-100 rounded-lg">
                    <Building className="w-5 h-5 text-purple-600" />
                  </div>
                  <div>
                    <p className="text-xs text-gray-500">Portfolio</p>
                    <p className="font-bold text-gray-800">Diversified</p>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Services Grid */}
      <section className="py-20 bg-white">
        <div className="max-w-7xl mx-auto px-6 lg:px-8">
          <h2 className="text-3xl font-bold text-black mb-12 text-center">Our NRI Services</h2>
          <div className="grid md:grid-cols-2 gap-8">
            {detailedServices.map((service, index) => {
              const IconComponent = service.icon;
              return (
                <div
                  key={service.id}
                  className="p-8 bg-gray-50 rounded-3xl border border-gray-100 hover:shadow-xl transition-all duration-500"
                >
                  <div className="flex items-center gap-4 mb-6">
                    <div className="p-4 bg-gradient-to-br from-violet-500 to-purple-500 rounded-2xl">
                      <IconComponent className="w-6 h-6 text-white" />
                    </div>
                    <h3 className="text-xl font-bold text-black">{service.title}</h3>
                  </div>
                  <p className="text-gray-600 mb-6">{service.description}</p>
                  <ul className="space-y-3">
                    {service.features.map((feature, idx) => (
                      <li key={idx} className="flex items-center gap-3">
                        <div className="p-1 bg-emerald-100 rounded-full">
                          <Check className="w-3 h-3 text-emerald-600" />
                        </div>
                        <span className="text-gray-600 text-sm">{feature}</span>
                      </li>
                    ))}
                  </ul>
                </div>
              );
            })}
          </div>
        </div>
      </section>

      {/* FAQ Section */}
      <section className="py-20 bg-gray-50">
        <div className="max-w-4xl mx-auto px-6 lg:px-8">
          <h2 className="text-3xl lg:text-4xl font-bold text-black mb-4 text-center">
            Frequently Asked Questions
          </h2>
          <p className="text-gray-500 text-center mb-12">
            Everything you need to know about NRI investments in India
          </p>
          
          <div className="space-y-4">
            {nriFAQs.map((faq, index) => (
              <div
                key={faq.id}
                className="bg-white rounded-2xl border border-gray-200 overflow-hidden"
              >
                <button
                  onClick={() => setOpenFAQ(openFAQ === faq.id ? null : faq.id)}
                  className="w-full px-6 py-5 flex items-center justify-between text-left hover:bg-gray-50 transition-colors"
                >
                  <span className="font-semibold text-black pr-4">{faq.question}</span>
                  <ChevronDown 
                    className={`w-5 h-5 text-gray-400 flex-shrink-0 transition-transform duration-300 ${
                      openFAQ === faq.id ? 'rotate-180' : ''
                    }`} 
                  />
                </button>
                <div
                  className={`overflow-hidden transition-all duration-300 ${
                    openFAQ === faq.id ? 'max-h-96' : 'max-h-0'
                  }`}
                >
                  <div className="px-6 pb-5 text-gray-600">
                    {faq.answer}
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Why Choose Us */}
      <section className="py-20 bg-gradient-to-br from-gray-900 to-black">
        <div className="max-w-7xl mx-auto px-6 lg:px-8">
          <h2 className="text-3xl lg:text-4xl font-bold text-white mb-12 text-center">Why NRIs Choose Frontier</h2>
          <div className="grid md:grid-cols-3 gap-8">
            <div className="text-center p-8 bg-white/5 rounded-3xl border border-white/10">
              <div className="inline-flex p-4 bg-gradient-to-br from-violet-500 to-purple-500 rounded-2xl mb-6">
                <Globe className="w-8 h-8 text-white" />
              </div>
              <h3 className="text-xl font-bold text-white mb-3">Cross-Border Expertise</h3>
              <p className="text-white/60">Deep understanding of international tax laws and investment regulations.</p>
            </div>
            <div className="text-center p-8 bg-white/5 rounded-3xl border border-white/10">
              <div className="inline-flex p-4 bg-gradient-to-br from-emerald-500 to-teal-500 rounded-2xl mb-6">
                <Shield className="w-8 h-8 text-white" />
              </div>
              <h3 className="text-xl font-bold text-white mb-3">Compliance First</h3>
              <p className="text-white/60">100% regulatory compliant solutions for peace of mind.</p>
            </div>
            <div className="text-center p-8 bg-white/5 rounded-3xl border border-white/10">
              <div className="inline-flex p-4 bg-gradient-to-br from-blue-500 to-cyan-500 rounded-2xl mb-6">
                <Users className="w-8 h-8 text-white" />
              </div>
              <h3 className="text-xl font-bold text-white mb-3">Dedicated Support</h3>
              <p className="text-white/60">Personal relationship manager available across time zones.</p>
            </div>
          </div>
        </div>
      </section>

      {/* CTA */}
      <section className="py-20 bg-white">
        <div className="max-w-4xl mx-auto px-6 lg:px-8 text-center">
          <h2 className="text-3xl lg:text-4xl font-bold text-black mb-6">
            Ready to optimize your NRI investments?
          </h2>
          <p className="text-gray-500 mb-10">
            Schedule a free consultation with our NRI specialists
          </p>
          <Link
            to="/contact"
            className="inline-flex items-center gap-3 px-8 py-4 bg-black text-white font-semibold rounded-full hover:shadow-lg transition-all duration-500 group"
          >
            Book a Consultation
            <ArrowRight className="w-5 h-5 group-hover:translate-x-1 transition-transform duration-300" />
          </Link>
        </div>
      </section>

      <Footer />
    </div>
  );
};

export default NRIPage;
