import React from 'react';
import Navbar from '../../components/Navbar';
import Footer from '../../components/Footer';
import { Link } from 'react-router-dom';
import { TrendingUp } from 'lucide-react';

const SIPEMIPage = () => {
  return (
    <div className="min-h-screen bg-gradient-to-br from-black via-gray-900 to-black">
      <Navbar />
      
      <div className="pt-32 pb-20 px-6">
        <div className="max-w-5xl mx-auto">
          <div className="text-center mb-16">
            <div className="inline-flex items-center justify-center w-16 h-16 bg-white/10 rounded-2xl mb-6">
              <TrendingUp className="w-8 h-8 text-white" />
            </div>
            <h1 className="text-4xl sm:text-5xl lg:text-6xl font-bold text-white mb-6">
              SIP vs EMI Calculator
            </h1>
            <p className="text-lg text-white/70 max-w-3xl mx-auto">
              Compare the power of systematic investment (SIP) versus loan repayment (EMI). Understand which strategy builds more wealth.
            </p>
          </div>

          <div className="grid md:grid-cols-2 gap-8 mb-12">
            <div className="bg-white/5 backdrop-blur-xl rounded-2xl p-8 border border-white/10">
              <h2 className="text-2xl font-bold text-white mb-4">📈 SIP: Building Wealth</h2>
              <p className="text-white/70 mb-6">
                Systematic Investment Plan helps you accumulate wealth through disciplined investing with the power of compounding.
              </p>
              <div className="space-y-3">
                <div className="flex items-start gap-2">
                  <span className="text-green-400">✓</span>
                  <span className="text-white/70">Wealth creation through compounding</span>
                </div>
                <div className="flex items-start gap-2">
                  <span className="text-green-400">✓</span>
                  <span className="text-white/70">Rupee cost averaging benefits</span>
                </div>
                <div className="flex items-start gap-2">
                  <span className="text-green-400">✓</span>
                  <span className="text-white/70">No debt burden</span>
                </div>
                <div className="flex items-start gap-2">
                  <span className="text-green-400">✓</span>
                  <span className="text-white/70">Tax benefits on ELSS</span>
                </div>
              </div>
            </div>

            <div className="bg-white/5 backdrop-blur-xl rounded-2xl p-8 border border-white/10">
              <h2 className="text-2xl font-bold text-white mb-4">💳 EMI: Repaying Debt</h2>
              <p className="text-white/70 mb-6">
                Equated Monthly Installment helps you acquire assets now but involves interest payments and debt obligations.
              </p>
              <div className="space-y-3">
                <div className="flex items-start gap-2">
                  <span className="text-orange-400">•</span>
                  <span className="text-white/70">Interest payments to lender</span>
                </div>
                <div className="flex items-start gap-2">
                  <span className="text-orange-400">•</span>
                  <span className="text-white/70">Debt burden and obligations</span>
                </div>
                <div className="flex items-start gap-2">
                  <span className="text-orange-400">•</span>
                  <span className="text-white/70">Asset depreciation risk</span>
                </div>
                <div className="flex items-start gap-2">
                  <span className="text-orange-400">•</span>
                  <span className="text-white/70">Limited tax benefits</span>
                </div>
              </div>
            </div>
          </div>

          <div className="bg-white/5 backdrop-blur-xl rounded-2xl p-8 border border-white/10 mb-12">
            <h3 className="text-2xl font-bold text-white mb-4">The Smart Approach</h3>
            <p className="text-white/70">
              Instead of taking a loan and paying EMI, consider saving the same amount through SIP. Over time, you can accumulate enough to buy the asset without debt, while your investments continue to grow. Our calculator shows you the exact difference in wealth creation between these two approaches.
            </p>
          </div>

          <div className="text-center">
            <p className="text-white/60 mb-6">Coming Soon: Interactive SIP vs EMI comparison tool</p>
            <Link
              to="/contact"
              className="inline-block px-8 py-4 bg-white text-black font-semibold rounded-full hover:shadow-[0_0_30px_rgba(255,255,255,0.3)] transition-all duration-300"
            >
              Compare SIP vs EMI
            </Link>
          </div>
        </div>
      </div>

      <Footer />
    </div>
  );
};

export default SIPEMIPage;