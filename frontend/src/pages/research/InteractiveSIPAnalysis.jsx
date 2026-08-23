import React, { useState } from 'react';
import Navbar from '../../components/Navbar';
import Footer from '../../components/Footer';
import { DollarSign, Calculator } from 'lucide-react';

const InteractiveSIPAnalysis = () => {
  const [inputs, setInputs] = useState({
    monthlySIP: 10000,
    years: 5,
    expectedReturn: 12
  });
  const [result, setResult] = useState(null);

  const calculateSIP = () => {
    const P = parseFloat(inputs.monthlySIP);
    const r = parseFloat(inputs.expectedReturn) / 12 / 100;
    const n = parseInt(inputs.years) * 12;

    const futureValue = P * (((Math.pow(1 + r, n) - 1) / r) * (1 + r));
    const invested = P * n;
    const returns = futureValue - invested;

    // Calculate yearly breakdown
    const yearlyData = [];
    for (let year = 1; year <= inputs.years; year++) {
      const months = year * 12;
      const fv = P * (((Math.pow(1 + r, months) - 1) / r) * (1 + r));
      const inv = P * months;
      yearlyData.push({
        year,
        invested: Math.round(inv),
        value: Math.round(fv),
        returns: Math.round(fv - inv)
      });
    }

    setResult({
      futureValue: Math.round(futureValue),
      invested: Math.round(invested),
      returns: Math.round(returns),
      yearlyBreakdown: yearlyData
    });
  };

  const formatCurrency = (value) => {
    return new Intl.NumberFormat('en-IN', {
      style: 'currency',
      currency: 'INR',
      maximumFractionDigits: 0
    }).format(value);
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-black via-gray-900 to-black">
      <Navbar />
      
      <div className="pt-32 pb-20 px-6">
        <div className="max-w-7xl mx-auto">
          <div className="text-center mb-16">
            <div className="inline-flex items-center justify-center w-16 h-16 bg-white/10 rounded-2xl mb-6">
              <DollarSign className="w-8 h-8 text-white" />
            </div>
            <h1 className="text-4xl sm:text-5xl lg:text-6xl font-bold text-white mb-6">
              Live SIP Analysis
            </h1>
            <p className="text-lg text-white/70 max-w-3xl mx-auto">
              Track and analyze your SIP investments with year-by-year breakdown
            </p>
          </div>

          <div className="grid lg:grid-cols-2 gap-8">
            {/* Input Form */}
            <div className="bg-white/5 backdrop-blur-xl rounded-2xl p-8 border border-white/10">
              <h2 className="text-2xl font-bold text-white mb-6 flex items-center gap-2">
                <Calculator className="w-6 h-6" />
                SIP Details
              </h2>
              
              <div className="space-y-6">
                <div>
                  <label className="block text-white mb-2 text-sm font-medium">
                    Monthly SIP Amount (₹)
                  </label>
                  <input
                    type="number"
                    value={inputs.monthlySIP}
                    onChange={(e) => setInputs({...inputs, monthlySIP: e.target.value})}
                    className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white focus:outline-none focus:border-white/40"
                  />
                </div>

                <div>
                  <label className="block text-white mb-2 text-sm font-medium">
                    Investment Period (Years)
                  </label>
                  <input
                    type="number"
                    value={inputs.years}
                    onChange={(e) => setInputs({...inputs, years: e.target.value})}
                    className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white focus:outline-none focus:border-white/40"
                  />
                </div>

                <div>
                  <label className="block text-white mb-2 text-sm font-medium">
                    Expected Annual Return (%)
                  </label>
                  <input
                    type="number"
                    step="0.1"
                    value={inputs.expectedReturn}
                    onChange={(e) => setInputs({...inputs, expectedReturn: e.target.value})}
                    className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white focus:outline-none focus:border-white/40"
                  />
                </div>

                <button
                  onClick={calculateSIP}
                  className="w-full py-3 bg-white text-black font-semibold rounded-lg hover:shadow-[0_0_30px_rgba(255,255,255,0.3)] transition-all duration-300"
                >
                  Analyze SIP
                </button>
              </div>
            </div>

            {/* Results */}
            <div className="bg-gradient-to-br from-white/5 to-white/10 backdrop-blur-xl rounded-2xl p-8 border border-white/10">
              <h2 className="text-2xl font-bold text-white mb-6">Analysis Results</h2>
              
              {result ? (
                <div className="space-y-6">
                  <div className="grid grid-cols-3 gap-4">
                    <div className="bg-white/10 rounded-lg p-4">
                      <p className="text-white/70 text-xs mb-1">Total Invested</p>
                      <p className="text-lg font-bold text-white">{formatCurrency(result.invested)}</p>
                    </div>
                    <div className="bg-green-500/20 rounded-lg p-4 border border-green-500/30">
                      <p className="text-green-300 text-xs mb-1">Returns</p>
                      <p className="text-lg font-bold text-white">{formatCurrency(result.returns)}</p>
                    </div>
                    <div className="bg-blue-500/20 rounded-lg p-4 border border-blue-500/30">
                      <p className="text-blue-300 text-xs mb-1">Future Value</p>
                      <p className="text-lg font-bold text-white">{formatCurrency(result.futureValue)}</p>
                    </div>
                  </div>

                  {/* Yearly Breakdown */}
                  <div>
                    <h3 className="text-white font-semibold mb-3">Year-by-Year Breakdown</h3>
                    <div className="space-y-2 max-h-64 overflow-y-auto">
                      {result.yearlyBreakdown.map((data) => (
                        <div key={data.year} className="bg-white/5 rounded-lg p-3 flex justify-between items-center">
                          <span className="text-white font-medium">Year {data.year}</span>
                          <div className="text-right">
                            <p className="text-white text-sm">{formatCurrency(data.value)}</p>
                            <p className="text-green-400 text-xs">+{formatCurrency(data.returns)}</p>
                          </div>
                        </div>
                      ))}
                    </div>
                  </div>
                </div>
              ) : (
                <div className="flex flex-col items-center justify-center h-full py-12">
                  <DollarSign className="w-16 h-16 text-white/30 mb-4" />
                  <p className="text-white/50 text-center">Enter your SIP details and click analyze</p>
                </div>
              )}
            </div>
          </div>
        </div>
      </div>

      <Footer />
    </div>
  );
};

export default InteractiveSIPAnalysis;