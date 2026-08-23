import React from 'react';
import Navbar from '../../components/Navbar';
import Footer from '../../components/Footer';
import { Link } from 'react-router-dom';
import { IndianRupee } from 'lucide-react';

const CrorepatiCalculatorPage = () => {
  return (
    <div className="min-h-screen bg-gradient-to-br from-black via-gray-900 to-black">
      <Navbar />
      
      <div className="pt-32 pb-20 px-6">
        <div className="max-w-5xl mx-auto">
          <div className="text-center mb-16">
            <div className="inline-flex items-center justify-center w-16 h-16 bg-white/10 rounded-2xl mb-6">
              <IndianRupee className="w-8 h-8 text-white" />
            </div>
            <h1 className="text-4xl sm:text-5xl lg:text-6xl font-bold text-white mb-6">
              Crorepati Calculator
            </h1>
            <p className="text-lg text-white/70 max-w-3xl mx-auto">
              Plan your path to ₹1 crore by estimating investment amounts, returns, and timelines. Get a clear roadmap for long-term wealth creation.
            </p>
          </div>

          <div className="grid md:grid-cols-2 gap-8 mb-12">
            <div className="bg-white/5 backdrop-blur-xl rounded-2xl p-8 border border-white/10">
              <img 
                src="https://frontierinvestments.co/images/rupeeModel.jpg" 
                alt="Crorepati Journey"
                className="rounded-xl mb-6 w-full"
              />
              <h2 className="text-2xl font-bold text-white mb-4">Your Journey to ₹1 Crore</h2>
              <p className="text-white/70 mb-6">
                Whether you're starting from scratch or already have investments, our Crorepati Calculator helps you understand exactly what it takes to reach the ₹1 crore milestone.
              </p>
              <div className="space-y-3">
                <div className="flex items-start gap-2">
                  <span className="text-white">✓</span>
                  <span className="text-white/70">Target Amount: Aim for ₹1 Cr+ corpus</span>
                </div>
                <div className="flex items-start gap-2">
                  <span className="text-white">✓</span>
                  <span className="text-white/70">Time Horizon: Set your goal year</span>
                </div>
                <div className="flex items-start gap-2">
                  <span className="text-white">✓</span>
                  <span className="text-white/70">SIP Needed: Plan monthly investment</span>
                </div>
              </div>
            </div>

            <div className="bg-white/5 backdrop-blur-xl rounded-2xl p-8 border border-white/10">
              <h3 className="text-2xl font-bold text-white mb-6">How It Works</h3>
              <div className="space-y-6">
                <div>
                  <div className="flex items-center gap-3 mb-2">
                    <div className="w-8 h-8 bg-white/10 rounded-full flex items-center justify-center">
                      <span className="text-white font-bold">1</span>
                    </div>
                    <h4 className="text-white font-semibold">Set Your Target</h4>
                  </div>
                  <p className="text-white/70 ml-11">Define your target corpus and time horizon</p>
                </div>
                <div>
                  <div className="flex items-center gap-3 mb-2">
                    <div className="w-8 h-8 bg-white/10 rounded-full flex items-center justify-center">
                      <span className="text-white font-bold">2</span>
                    </div>
                    <h4 className="text-white font-semibold">Enter Details</h4>
                  </div>
                  <p className="text-white/70 ml-11">Input your current savings and expected returns</p>
                </div>
                <div>
                  <div className="flex items-center gap-3 mb-2">
                    <div className="w-8 h-8 bg-white/10 rounded-full flex items-center justify-center">
                      <span className="text-white font-bold">3</span>
                    </div>
                    <h4 className="text-white font-semibold">Get Your Plan</h4>
                  </div>
                  <p className="text-white/70 ml-11">Receive monthly SIP amount needed to reach your goal</p>
                </div>
              </div>
            </div>
          </div>

          <div className="text-center">
            <p className="text-white/60 mb-6">Coming Soon: Interactive Crorepati Calculator</p>
            <Link
              to="/contact"
              className="inline-block px-8 py-4 bg-white text-black font-semibold rounded-full hover:shadow-[0_0_30px_rgba(255,255,255,0.3)] transition-all duration-300"
            >
              Start Your Crorepati Journey
            </Link>
          </div>
        </div>
      </div>

      <Footer />
    </div>
  );
};

export default CrorepatiCalculatorPage;