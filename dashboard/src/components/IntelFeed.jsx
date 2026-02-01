
import React from 'react';
import { cn } from '../lib/utils';
import { Terminal } from 'lucide-react';

const IntelFeed = ({ feed }) => {
    return (
        <div className="border border-cyber-grid bg-cyber-card/50 p-4 rounded-sm min-h-[150px]">
            <div className="flex items-center gap-2 mb-3 border-b border-cyber-grid pb-2">
                <Terminal className="w-4 h-4 text-cyber-neon" />
                <h2 className="text-sm font-mono text-cyber-neon uppercase tracking-wider">Intel Feed</h2>
            </div>

            <div className="space-y-2 font-mono text-xs max-h-[200px] overflow-y-auto pr-2 custom-scrollbar">
                {feed.length === 0 ? (
                    <div className="text-cyber-text/30 italic">> No active threats detected. Monitoring channels...</div>
                ) : (
                    feed.map((item, idx) => (
                        <div key={idx} className={cn(
                            "p-2 border-l-2 bg-cyber-bg/50",
                            item.urgency === 'critical' ? "border-cyber-critical text-cyber-critical" :
                                item.urgency === 'high' ? "border-cyber-warning text-cyber-warning" :
                                    "border-cyber-neon/50 text-cyber-text"
                        )}>
                            <div className="flex justify-between opacity-70 text-[10px] mb-1">
                                <span>{item.source}</span>
                                <span>{new Date(item.timestamp || Date.now()).toLocaleTimeString()}</span>
                            </div>
                            <div>> {item.content}</div>
                        </div>
                    ))
                )}
            </div>
        </div>
    );
};

export default IntelFeed;
