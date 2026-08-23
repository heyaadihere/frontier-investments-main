import React from 'react';
import Navbar from '../../components/Navbar';
import Footer from '../../components/Footer';
import { Link } from 'react-router-dom';
import { AlertCircle } from 'lucide-react';

const EmergencyPlanningPage = () => {
  return (
    <div className="min-h-screen bg-gradient-to-br from-black via-gray-900 to-black">
      <Navbar />
      
      <div className="pt-32 pb-20 px-6">
        <div className="max-w-5xl mx-auto">
          <div className="text-center mb-16">
            <div className="inline-flex items-center justify-center w-16 h-16 bg-white/10 rounded-2xl mb-6">
              <AlertCircle className="w-8 h-8 text-white" />
            </div>
            <h1 className="text-4xl sm:text-5xl lg:text-6xl font-bold text-white mb-6">
              Emergency Fund Calculator
            </h1>
            <p className="text-lg text-white/70 max-w-3xl mx-auto">
              Calculate how much emergency fund you need to secure your family against unexpected financial shocks.
            </p>
          </div>

          <div className="grid md:grid-cols-2 gap-8 mb-12">
            <div className="bg-white/5 backdrop-blur-xl rounded-2xl p-8 border border-white/10">
              <img 
                src="https://frontierinvestments.co/images/emergency.jpg" 
                alt="Emergency Planning"
                className="rounded-xl mb-6 w-full"
              />
            </div>

            <div className="bg-white/5 backdrop-blur-xl rounded-2xl p-8 border border-white/10">
              <h2 className="text-2xl font-bold text-white mb-6">Why You Need an Emergency Fund</h2>
              <p className="text-white/70 mb-6">
                Life is unpredictable. Job loss, medical emergencies, or unexpected repairs can derail your finances. An emergency fund acts as your financial safety net.
              </p>
              <div className="space-y-4">
                <div className="flex items-start gap-3">
                  <span className="text-white">✓</span>
                  <div>
                    <h4 className="text-white font-semibold">Fund Size</h4>
                    <p className="text-white/70 text-sm">Typically 6-12 months of expenses</p>
                  </div>
                </div>
                <div className="flex items-start gap-3">
                  <span className="text-white">✓</span>
                  <div>
                    <h4 className="text-white font-semibold">High Liquidity</h4>
                    <p className="text-white/70 text-sm">Keep it accessible in liquid funds</p>
                  </div>
                </div>
                <div className="flex items-start gap-3">
                  <span className="text-white">✓</span>
                  <div>
                    <h4 className="text-white font-semibold">Low Risk</h4>
                    <p className="text-white/70 text-sm">Invest in safe, stable instruments</p>
                  </div>
                </div>
              </div>
            </div>
          </div>

          <div className="bg-white/5 backdrop-blur-xl rounded-2xl p-8 border border-white/10 mb-12">
            <h3 className="text-2xl font-bold text-white mb-6">How Much Do You Need?</h3>
            <div className="space-y-4 text-white/70">
              <p>
                Your emergency fund should cover your essential monthly expenses multiplied by 6-12 months. Consider:
              </p>
              <ul className="list-disc list-inside space-y-2 ml-4">
                <li>Housing costs (rent/EMI)</li>
                <li>Utilities and groceries</li>
                <li>Insurance premiums</li>
                <li>Loan repayments</li>
                <li>Healthcare and medicines</li>
                <li>Transportation</li>
              </ul>
            </div>
          </div>

          <div className="text-center">
            <p className="text-white/60 mb-6">Coming Soon: Interactive Emergency Fund Calculator</p>
            <Link
              to="/contact"
              className="inline-block px-8 py-4 bg-white text-black font-semibold rounded-full hover:shadow-[0_0_30px_rgba(255,255,255,0.3)] transition-all duration-300"
            >
              Calculate Your Emergency Fund
            </Link>
          </div>
        </div>
      </div>

      <Footer />
    </div>
  );
};

export default EmergencyPlanningPage;