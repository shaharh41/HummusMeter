
import React from 'react';
import { cn } from '../lib/utils';
import { ShieldAlert, RefreshCw } from 'lucide-react';

const Header = ({ status, lastUpdated }) => {
    const { index_level, label } = status;

    // Level Color Logic
    const getLevelColor = (level) => {
        if (level >= 5) return "text-cyber-critical drop-shadow-[0_0_10px_rgba(255,0,60,0.8)]";
        if (level === 4) return "text-cyber-warning drop-shadow-[0_0_8px_rgba(255,204,0,0.8)]";
        if (level === 3) return "text-yellow-400";
        if (level === 2) return "text-orange-300";
        return "text-cyber-neon drop-shadow-[0_0_5px_rgba(0,240,255,0.5)]";
    };

    return (
        <div className="mb-6 space-y-4">
            <div className="flex justify-between items-end border-b border-cyber-grid pb-4">
                <div>
                    <h1 className="text-3xl md:text-4xl font-black italic tracking-tighter text-white uppercase">
                        Hakirya <span className="text-cyber-neon">Pizza Index</span>
                    </h1>
                    <p className="text-xs font-mono text-cyber-text/50 mt-1 flex items-center gap-2">
                        <span className="w-2 h-2 rounded-full bg-green-500 animate-pulse"></span>
                        SYSTEM ONLINE // B.L.A.S.T. PROTOCOL ACTIVE
                    </p>
                </div>

                <div className="text-right">
                    <div className="text-[10px] font-mono text-cyber-text/40 mb-1">LAST UPDATE: {new Date(lastUpdated).toLocaleTimeString()}</div>
                </div>
            </div>

            {/* Main Status Banner */}
            <div className={cn(
                "border-2 p-4 md:p-6 flex items-center justify-center gap-4 relative overflow-hidden",
                index_level >= 4 ? "border-cyber-critical bg-cyber-critical/10" :
                    index_level >= 3 ? "border-cyber-warning bg-cyber-warning/10" :
                        "border-cyber-neon bg-cyber-neon/5"
            )}>
                {/* Background Grid Animation */}
                <div className="absolute inset-0 opacity-10 bg-[url('https://grainy-gradients.vercel.app/noise.svg')]"></div>

                <ShieldAlert className={cn("w-12 h-12 md:w-16 md:h-16", getLevelColor(index_level))} />

                <div className="text-center z-10">
                    <div className="text-xs md:text-sm font-mono text-cyber-text/70 tracking-[0.2em] mb-1">CURRENT DEFCON STATUS</div>
                    <div className={cn("text-2xl md:text-4xl font-black font-mono uppercase", getLevelColor(index_level))}>
                        {label || "LOADING..."}
                    </div>
                </div>
            </div>
        </div>
    );
};

export default Header;
