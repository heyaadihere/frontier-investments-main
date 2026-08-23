import React, { useState } from 'react';
import Navbar from '../../components/Navbar';
import Footer from '../../components/Footer';
import { TrendingUp, Search } from 'lucide-react';

const InteractiveSchemePerformance = () => {
  const [selectedScheme, setSelectedScheme] = useState('');
  const [timeframe, setTimeframe] = useState('1year');

  // Sample data for mutual fund schemes
  const schemes = [
    { id: 1, name: 'HDFC Equity Fund - Growth', category: 'Large Cap', aum: '₹45,231 Cr' },
    { id: 2, name: 'ICICI Prudential Bluechip Fund', category: 'Large Cap', aum: '₹38,456 Cr' },
    { id: 3, name: 'SBI Small Cap Fund - Regular', category: 'Small Cap', aum: '₹12,345 Cr' },
    { id: 4, name: 'Axis Mid Cap Fund - Direct', category: 'Mid Cap', aum: '₹28,901 Cr' },
    { id: 5, name: 'Parag Parikh Flexi Cap Fund', category: 'Flexi Cap', aum: '₹52,678 Cr' },
  ];

  const performanceData = {
    '1': { returns: '8.5%', categoryAvg: '7.2%', rank: '12/156', volatility: 'Medium' },
    '2': { returns: '9.2%', categoryAvg: '7.2%', rank: '8/156', volatility: 'Low' },
    '3': { returns: '15.8%', categoryAvg: '12.4%', rank: '24/198', volatility: 'High' },
    '4': { returns: '11.3%', categoryAvg: '9.8%', rank: '15/142', volatility: 'Medium' },
    '5': { returns: '12.7%', categoryAvg: '8.5%', rank: '6/234', volatility: 'Medium' },
  };

  const timeframeReturns = {
    '1': { '1month': '2.1%', '3month': '4.5%', '6month': '6.2%', '1year': '8.5%', '3year': '12.8%', '5year': '15.2%' },
    '2': { '1month': '2.5%', '3month': '5.1%', '6month': '7.1%', '1year': '9.2%', '3year': '13.5%', '5year': '16.1%' },
    '3': { '1month': '4.2%', '3month': '8.5%', '6month': '12.3%', '1year': '15.8%', '3year': '18.5%', '5year': '22.3%' },
    '4': { '1month': '3.1%', '3month': '6.2%', '6month': '8.9%', '1year': '11.3%', '3year': '15.2%', '5year': '18.7%' },
    '5': { '1month': '3.5%', '3month': '7.1%', '6month': '9.5%', '1year': '12.7%', '3year': '16.8%', '5year': '19.5%' },
  };

  const selectedData = selectedScheme ? performanceData[selectedScheme] : null;
  const returns = selectedScheme ? timeframeReturns[selectedScheme] : null;

  return (
    <div className="min-h-screen bg-gradient-to-br from-black via-gray-900 to-black">
      <Navbar />
      
      <div className="pt-32 pb-20 px-6">
        <div className="max-w-7xl mx-auto">
          <div className="text-center mb-16">
            <div className="inline-flex items-center justify-center w-16 h-16 bg-white/10 rounded-2xl mb-6">
              <TrendingUp className="w-8 h-8 text-white" />
            </div>
            <h1 className="text-4xl sm:text-5xl lg:text-6xl font-bold text-white mb-6">
              Scheme Performance Tracker
            </h1>
            <p className="text-lg text-white/70 max-w-3xl mx-auto">
              Compare and analyze mutual fund scheme performance across different time periods
            </p>
          </div>

          {/* Scheme Selection */}
          <div className="bg-white/5 backdrop-blur-xl rounded-2xl p-8 border border-white/10 mb-8">
            <h2 className="text-2xl font-bold text-white mb-6 flex items-center gap-2">
              <Search className="w-6 h-6" />
              Select Scheme
            </h2>
            
            <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-4">
              {schemes.map((scheme) => (
                <button
                  key={scheme.id}
                  onClick={() => setSelectedScheme(scheme.id.toString())}
                  className={`p-4 rounded-xl border-2 transition-all text-left ${
                    selectedScheme === scheme.id.toString()
                      ? 'border-blue-500 bg-blue-500/20'
                      : 'border-white/10 bg-white/5 hover:border-white/30'
                  }`}
                >
                  <h3 className="text-white font-semibold mb-2">{scheme.name}</h3>
                  <div className="flex justify-between items-center">
                    <span className="text-white/60 text-sm">{scheme.category}</span>
                    <span className="text-white/60 text-sm">{scheme.aum}</span>
                  </div>
                </button>
              ))}
            </div>
          </div>

          {/* Performance Results */}
          {selectedData && (
            <div className="space-y-8">
              {/* Key Metrics */}
              <div className="grid md:grid-cols-4 gap-6">
                <div className="bg-gradient-to-br from-green-500/20 to-emerald-500/20 backdrop-blur-xl rounded-xl p-6 border border-green-500/30">
                  <p className="text-green-300 text-sm mb-2">1 Year Returns</p>
                  <p className="text-3xl font-bold text-white">{selectedData.returns}</p>
                </div>
                <div className="bg-white/5 backdrop-blur-xl rounded-xl p-6 border border-white/10">
                  <p className="text-white/70 text-sm mb-2">Category Average</p>
                  <p className="text-3xl font-bold text-white">{selectedData.categoryAvg}</p>
                </div>
                <div className="bg-white/5 backdrop-blur-xl rounded-xl p-6 border border-white/10">
                  <p className="text-white/70 text-sm mb-2">Category Rank</p>
                  <p className="text-3xl font-bold text-white">{selectedData.rank}</p>
                </div>
                <div className="bg-white/5 backdrop-blur-xl rounded-xl p-6 border border-white/10">
                  <p className="text-white/70 text-sm mb-2">Volatility</p>
                  <p className="text-3xl font-bold text-white">{selectedData.volatility}</p>
                </div>
              </div>

              {/* Returns Table */}
              <div className="bg-white/5 backdrop-blur-xl rounded-2xl p-8 border border-white/10">
                <h3 className="text-2xl font-bold text-white mb-6">Historical Returns</h3>
                <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-4">
                  {Object.entries(returns).map(([period, value]) => (
                    <div key={period} className="bg-white/5 rounded-lg p-4 text-center">
                      <p className="text-white/60 text-sm mb-1">
                        {period === '1month' ? '1 Month' :
                         period === '3month' ? '3 Months' :
                         period === '6month' ? '6 Months' :
                         period === '1year' ? '1 Year' :
                         period === '3year' ? '3 Years' : '5 Years'}
                      </p>
                      <p className="text-xl font-bold text-green-400">{value}</p>
                    </div>
                  ))}
                </div>
              </div>

              {/* Insights */}
              <div className="bg-blue-500/10 border border-blue-500/30 rounded-xl p-6">
                <h3 className="text-xl font-bold text-blue-300 mb-3">💡 Key Insights</h3>
                <ul className="space-y-2 text-white/70">
                  <li>• This fund has outperformed its category average by {parseFloat(selectedData.returns) - parseFloat(selectedData.categoryAvg)}%</li>
                  <li>• Ranked in the top 10% of its category based on consistent performance</li>
                  <li>• {selectedData.volatility} volatility indicates {selectedData.volatility === 'Low' ? 'stable' : selectedData.volatility === 'Medium' ? 'moderate' : 'higher'} risk profile</li>
                </ul>
              </div>
            </div>
          )}

          {!selectedData && (
            <div className="bg-white/5 backdrop-blur-xl rounded-2xl p-12 border border-white/10 text-center">
              <TrendingUp className="w-16 h-16 text-white/30 mx-auto mb-4" />
              <p className="text-white/50 text-lg">Select a scheme above to view detailed performance analysis</p>
            </div>
          )}
        </div>
      </div>

      <Footer />
    </div>
  );
};

export default InteractiveSchemePerformance;