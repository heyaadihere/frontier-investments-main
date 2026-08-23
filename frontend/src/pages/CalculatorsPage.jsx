import React, { useState } from 'react';
import Navbar from '../components/Navbar';
import Footer from '../components/Footer';
import { calculators } from '../data/mockData';
import { BarChart3, Activity, TrendingUp, GitCompare, PieChart, LineChart, ArrowRight, Calculator, IndianRupee } from 'lucide-react';
import { Link } from 'react-router-dom';

const iconMap = {
  BarChart3,
  Activity,
  TrendingUp,
  GitCompare,
  PieChart,
  LineChart
};

const CalculatorsPage = () => {
  const [sipAmount, setSipAmount] = useState(10000);
  const [sipYears, setSipYears] = useState(10);
  const [sipReturn, setSipReturn] = useState(12);

  const calculateSIP = () => {
    const monthlyRate = sipReturn / 12 / 100;
    const months = sipYears * 12;
    const futureValue = sipAmount * ((Math.pow(1 + monthlyRate, months) - 1) / monthlyRate) * (1 + monthlyRate);
    return Math.round(futureValue);
  };

  const formatCurrency = (amount) => {
    if (amount >= 10000000) {
      return `₹${(amount / 10000000).toFixed(2)} Cr`;
    } else if (amount >= 100000) {
      return `₹${(amount / 100000).toFixed(2)} L`;
    }
    return `₹${amount.toLocaleString()}`;
  };

  const totalInvestment = sipAmount * sipYears * 12;
  const totalValue = calculateSIP();
  const totalGains = totalValue - totalInvestment;

  return (
    <div className="min-h-screen bg-black">
      <Navbar />
      
      {/* Hero Section */}
      <section className="pt-32 pb-20 relative overflow-hidden">
        <div className="absolute inset-0">
          <div className="absolute top-1/4 left-1/4 w-96 h-96 bg-emerald-500/10 rounded-full blur-3xl" />
          <div className="absolute bottom-1/4 right-1/4 w-96 h-96 bg-cyan-500/10 rounded-full blur-3xl" />
        </div>

        <div className="max-w-7xl mx-auto px-6 lg:px-8 relative z-10">
          <div className="max-w-3xl">
            <span className="text-white/40 text-sm uppercase tracking-widest mb-4 block">RESEARCH & CALCULATORS</span>
            <h1 className="text-5xl lg:text-7xl font-bold text-white mb-6">
              Mutual Fund
              <br />
              <span className="text-transparent bg-clip-text bg-gradient-to-r from-emerald-400 to-cyan-400">
                Research Tools
              </span>
            </h1>
            <p className="text-xl text-white/60 leading-relaxed">
              Powerful calculators and research tools to help you make 
              informed investment decisions.
            </p>
          </div>
        </div>
      </section>

      {/* SIP Calculator Section */}
      <section className="py-20 bg-gradient-to-b from-black to-gray-900">
        <div className="max-w-7xl mx-auto px-6 lg:px-8">
          <div className="grid lg:grid-cols-2 gap-12 items-center">
            {/* Calculator Inputs */}
            <div className="bg-white/5 backdrop-blur-sm rounded-3xl p-8 border border-white/10">
              <div className="flex items-center gap-3 mb-8">
                <div className="p-3 bg-gradient-to-br from-emerald-500 to-cyan-500 rounded-xl">
                  <Calculator className="w-6 h-6 text-white" />
                </div>
                <h2 className="text-2xl font-bold text-white">SIP Calculator</h2>
              </div>

              {/* Monthly Investment */}
              <div className="mb-8">
                <div className="flex justify-between mb-2">
                  <label className="text-white/60 text-sm">Monthly Investment</label>
                  <span className="text-white font-semibold">₹{sipAmount.toLocaleString()}</span>
                </div>
                <input
                  type="range"
                  min="1000"
                  max="100000"
                  step="1000"
                  value={sipAmount}
                  onChange={(e) => setSipAmount(Number(e.target.value))}
                  className="w-full h-2 bg-white/10 rounded-lg appearance-none cursor-pointer accent-emerald-500"
                />
              </div>

              {/* Investment Period */}
              <div className="mb-8">
                <div className="flex justify-between mb-2">
                  <label className="text-white/60 text-sm">Investment Period</label>
                  <span className="text-white font-semibold">{sipYears} Years</span>
                </div>
                <input
                  type="range"
                  min="1"
                  max="30"
                  value={sipYears}
                  onChange={(e) => setSipYears(Number(e.target.value))}
                  className="w-full h-2 bg-white/10 rounded-lg appearance-none cursor-pointer accent-emerald-500"
                />
              </div>

              {/* Expected Return */}
              <div className="mb-8">
                <div className="flex justify-between mb-2">
                  <label className="text-white/60 text-sm">Expected Annual Return</label>
                  <span className="text-white font-semibold">{sipReturn}%</span>
                </div>
                <input
                  type="range"
                  min="5"
                  max="25"
                  value={sipReturn}
                  onChange={(e) => setSipReturn(Number(e.target.value))}
                  className="w-full h-2 bg-white/10 rounded-lg appearance-none cursor-pointer accent-emerald-500"
                />
              </div>
            </div>

            {/* Calculator Results */}
            <div className="space-y-6">
              <div className="bg-gradient-to-br from-emerald-500/20 to-cyan-500/20 rounded-3xl p-8 border border-white/10">
                <p className="text-white/60 text-sm mb-2">Total Value</p>
                <h3 className="text-4xl lg:text-5xl font-bold text-white">
                  {formatCurrency(totalValue)}
                </h3>
              </div>

              <div className="grid grid-cols-2 gap-6">
                <div className="bg-white/5 rounded-2xl p-6 border border-white/10">
                  <p className="text-white/60 text-sm mb-2">Total Investment</p>
                  <p className="text-2xl font-bold text-white">{formatCurrency(totalInvestment)}</p>
                </div>
                <div className="bg-white/5 rounded-2xl p-6 border border-white/10">
                  <p className="text-white/60 text-sm mb-2">Total Gains</p>
                  <p className="text-2xl font-bold text-emerald-400">{formatCurrency(totalGains)}</p>
                </div>
              </div>

              <Link
                to="/contact"
                className="inline-flex items-center gap-3 px-8 py-4 bg-white text-black font-semibold rounded-full hover:shadow-[0_0_40px_rgba(255,255,255,0.3)] transition-all duration-500 group w-full justify-center"
              >
                Start Investing
                <ArrowRight className="w-5 h-5 group-hover:translate-x-1 transition-transform duration-300" />
              </Link>
            </div>
          </div>
        </div>
      </section>

      {/* Research Tools Grid */}
      <section className="py-20 bg-white">
        <div className="max-w-7xl mx-auto px-6 lg:px-8">
          <h2 className="text-3xl font-bold text-black mb-12">Research Tools</h2>
          <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
            {calculators.map((calc, index) => {
              const IconComponent = iconMap[calc.icon];
              return (
                <div
                  key={calc.id}
                  className="group p-8 bg-gray-50 rounded-3xl border border-gray-100 hover:bg-white hover:shadow-xl hover:-translate-y-1 transition-all duration-500"
                >
                  <div className="flex items-start justify-between mb-6">
                    <div className="p-4 bg-black rounded-2xl group-hover:scale-110 transition-transform duration-500">
                      {IconComponent && <IconComponent className="w-6 h-6 text-white" />}
                    </div>
                    <ArrowRight className="w-5 h-5 text-gray-300 group-hover:text-black group-hover:translate-x-1 transition-all duration-300" />
                  </div>
                  <h3 className="text-xl font-bold text-black mb-3">{calc.title}</h3>
                  <p className="text-gray-500 text-sm leading-relaxed">{calc.description}</p>
                </div>
              );
            })}
          </div>
        </div>
      </section>

      {/* Featured Calculators */}
      <section className="py-20 bg-gray-50">
        <div className="max-w-7xl mx-auto px-6 lg:px-8">
          <h2 className="text-3xl font-bold text-black mb-12">Featured Calculators</h2>
          <div className="grid lg:grid-cols-2 gap-8">
            <div className="relative p-10 bg-gradient-to-br from-emerald-500 to-cyan-500 rounded-3xl overflow-hidden">
              <div className="absolute top-0 right-0 w-64 h-64 bg-white/20 rounded-full blur-3xl" />
              <div className="relative z-10">
                <span className="inline-block px-4 py-1 bg-white/20 rounded-full text-white text-sm font-medium mb-6">
                  Popular
                </span>
                <h3 className="text-3xl font-bold text-white mb-4">Crorepati Calculator</h3>
                <p className="text-white/90 mb-8">
                  Plan your path to ₹1 crore by estimating investment amounts, 
                  returns, and timelines. Get a clear roadmap for long-term wealth creation.
                </p>
                <button className="inline-flex items-center gap-2 px-6 py-3 bg-white text-black font-semibold rounded-full hover:shadow-lg transition-all duration-300 group">
                  Calculate Now
                  <ArrowRight className="w-4 h-4 group-hover:translate-x-1 transition-transform duration-300" />
                </button>
              </div>
            </div>

            <div className="relative p-10 bg-gradient-to-br from-purple-500 to-pink-500 rounded-3xl overflow-hidden">
              <div className="absolute top-0 right-0 w-64 h-64 bg-white/20 rounded-full blur-3xl" />
              <div className="relative z-10">
                <span className="inline-block px-4 py-1 bg-white/20 rounded-full text-white text-sm font-medium mb-6">
                  Trending
                </span>
                <h3 className="text-3xl font-bold text-white mb-4">SIP vs EMI</h3>
                <p className="text-white/90 mb-8">
                  Compare the power of systematic investing against loan EMIs. 
                  Understand how small investments can outpace debt payments.
                </p>
                <button className="inline-flex items-center gap-2 px-6 py-3 bg-white text-black font-semibold rounded-full hover:shadow-lg transition-all duration-300 group">
                  Compare Now
                  <ArrowRight className="w-4 h-4 group-hover:translate-x-1 transition-transform duration-300" />
                </button>
              </div>
            </div>
          </div>
        </div>
      </section>

      <Footer />
    </div>
  );
};

export default CalculatorsPage;
