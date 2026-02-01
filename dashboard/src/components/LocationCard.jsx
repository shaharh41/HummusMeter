
import React from 'react';
import { cn } from '../lib/utils';
import { User, Activity, AlertTriangle } from 'lucide-react';

const LocationCard = ({ location }) => {
    const { name, live_data } = location;
    const { current_busyness_percent, normal_busyness_percent, is_outlier, outlier_score } = live_data;

    // Aesthetic logic
    const isHigh = current_busyness_percent > 70;
    const isAnom = is_outlier;

    return (
        <div className={cn(
            "relative p-4 border border-cyber-grid bg-cyber-card rounded-sm overflow-hidden group hover:border-cyber-neon transition-colors duration-300",
            isAnom && "border-cyber-warning"
        )}>
            {/* Corner Accents */}
            <div className="absolute top-0 left-0 w-2 h-2 border-t border-l border-cyber-neon/50"></div>
            <div className="absolute top-0 right-0 w-2 h-2 border-t border-r border-cyber-neon/50"></div>
            <div className="absolute bottom-0 left-0 w-2 h-2 border-b border-l border-cyber-neon/50"></div>
            <div className="absolute bottom-0 right-0 w-2 h-2 border-b border-r border-cyber-neon/50"></div>

            <div className="flex justify-between items-start mb-2">
                <h3 className="text-cyber-neon font-mono text-lg truncate pr-2">{name}</h3>
                {isAnom && <AlertTriangle className="text-cyber-warning w-5 h-5 animate-pulse" />}
            </div>

            <div className="space-y-4">
                {/* Live Bar */}
                <div>
                    <div className="flex justify-between text-xs text-cyber-text/60 font-mono mb-1">
                        <span>LIVE ACTIVITY</span>
                        <span className={isAnom ? "text-cyber-warning" : "text-cyber-neon"}>{current_busyness_percent}%</span>
                    </div>
                    <div className="h-2 w-full bg-cyber-grid relative overflow-hidden">
                        <div
                            className={cn("h-full transition-all duration-1000", isAnom ? "bg-cyber-warning" : "bg-cyber-neon")}
                            style={{ width: `${current_busyness_percent}%` }}
                        ></div>
                        {/* Scanline effect on bar */}
                        <div className="absolute inset-0 bg-white/10 w-full h-full animate-pulse-slow"></div>
                    </div>
                </div>

                {/* Normal Comparison */}
                <div className="flex justify-between items-center text-xs font-mono text-cyber-text/50">
                    <div className="flex items-center gap-1">
                        <Activity className="w-3 h-3" />
                        <span>NORMAL: {normal_busyness_percent}%</span>
                    </div>
                    {isAnom && (
                        <span className="text-cyber-warning font-bold">
                            DEV: +{outlier_score}σ
                        </span>
                    )}
                </div>
            </div>
        </div>
    );
};

export default LocationCard;
