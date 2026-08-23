import React, { useRef, useState, useEffect } from 'react';
import { team } from '../data/mockData';
import { ArrowRight, Linkedin, Twitter } from 'lucide-react';
import { Link } from 'react-router-dom';

const TeamSection = () => {
  const [isVisible, setIsVisible] = useState(false);
  const [hoveredMember, setHoveredMember] = useState(null);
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

  return (
    <section ref={sectionRef} className="py-32 bg-gray-50 relative overflow-hidden">
      {/* Decorative Elements */}
      <div className="absolute top-0 right-0 w-1/3 h-full bg-gradient-to-l from-gray-100 to-transparent" />
      <div className="absolute bottom-0 left-0 w-1/2 h-1/2 bg-gradient-to-tr from-gray-100 to-transparent" />

      <div className="max-w-7xl mx-auto px-6 lg:px-8 relative z-10">
        <div className={`flex flex-col lg:flex-row lg:items-end justify-between mb-16 transform transition-all duration-1000 ${
          isVisible ? 'translate-y-0 opacity-100' : 'translate-y-10 opacity-0'
        }`}>
          <div>
            <span className="text-gray-400 text-sm uppercase tracking-widest mb-4 block">LEADERSHIP</span>
            <h2 className="text-4xl lg:text-5xl font-bold text-black">
              Meet our team
              <br />
              <span className="text-transparent bg-clip-text bg-gradient-to-r from-gray-600 to-black">
                of experts
              </span>
            </h2>
          </div>
          <Link
            to="/team"
            className="mt-6 lg:mt-0 inline-flex items-center gap-2 text-gray-500 hover:text-black transition-colors duration-300 group"
          >
            See all members
            <ArrowRight className="w-4 h-4 transform group-hover:translate-x-1 transition-transform duration-300" />
          </Link>
        </div>

        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-8">
          {team.map((member, index) => (
            <div
              key={member.id}
              className={`group relative transform transition-all duration-700 ${
                isVisible
                  ? 'translate-y-0 opacity-100'
                  : 'translate-y-10 opacity-0'
              }`}
              style={{ transitionDelay: `${index * 150}ms` }}
              onMouseEnter={() => setHoveredMember(member.id)}
              onMouseLeave={() => setHoveredMember(null)}
            >
              <div className="relative overflow-hidden rounded-3xl bg-white shadow-lg hover:shadow-2xl transition-all duration-500">
                {/* Image Container */}
                <div className="relative h-80 overflow-hidden">
                  <img
                    src={member.image}
                    alt={member.name}
                    className="w-full h-full object-cover transform transition-transform duration-700 group-hover:scale-110"
                  />
                  {/* Overlay */}
                  <div className="absolute inset-0 bg-gradient-to-t from-black/80 via-black/20 to-transparent opacity-60 group-hover:opacity-80 transition-opacity duration-500" />

                  {/* Social Links */}
                  <div className={`absolute top-4 right-4 flex gap-2 transform transition-all duration-500 ${
                    hoveredMember === member.id ? 'translate-y-0 opacity-100' : '-translate-y-4 opacity-0'
                  }`}>
                    <a href="#" className="p-2 bg-white/20 backdrop-blur-sm rounded-full hover:bg-white/30 transition-colors duration-300">
                      <Linkedin className="w-4 h-4 text-white" />
                    </a>
                    <a href="#" className="p-2 bg-white/20 backdrop-blur-sm rounded-full hover:bg-white/30 transition-colors duration-300">
                      <Twitter className="w-4 h-4 text-white" />
                    </a>
                  </div>

                  {/* Info Overlay */}
                  <div className="absolute bottom-0 left-0 right-0 p-6">
                    <h3 className="text-xl font-bold text-white mb-1">{member.name}</h3>
                    <p className="text-white/80 text-sm mb-2">{member.role}</p>
                    <p className="text-white/60 text-xs">{member.description}</p>
                  </div>
                </div>
              </div>
            </div>
          ))}
        </div>

        {/* Quote Section */}
        <div className={`mt-20 p-10 lg:p-16 bg-black rounded-3xl relative overflow-hidden transform transition-all duration-1000 delay-500 ${
          isVisible ? 'translate-y-0 opacity-100' : 'translate-y-10 opacity-0'
        }`}>
          <div className="absolute inset-0 opacity-10">
            <div className="absolute top-10 left-10 w-40 h-40 bg-white rounded-full blur-3xl" />
            <div className="absolute bottom-10 right-10 w-60 h-60 bg-white rounded-full blur-3xl" />
          </div>

          <div className="relative z-10 flex flex-col lg:flex-row items-center gap-10">
            <div className="flex-shrink-0">
              <img
                src={team[0].image}
                alt="Founder"
                className="w-24 h-24 lg:w-32 lg:h-32 rounded-full object-cover border-4 border-white/20"
              />
            </div>
            <div>
              <p className="text-white text-xl lg:text-2xl leading-relaxed mb-6">
                "Traditional wealth management is broken & you need a better way to manage your money.
                Using unbiased data driven decisions, we ensure your investment journey is successful
                so you can focus on what matters most to you."
              </p>
              <div>
                <h4 className="text-white font-bold">{team[0].name}</h4>
                <p className="text-white/60 text-sm">{team[0].role}, Frontier Investments</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
};

export default TeamSection;
