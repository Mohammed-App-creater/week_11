import React from 'react';
import { TrendingUp, Activity, BarChart3, ArrowRight } from 'lucide-react';

const MetricCard = ({ title, value, subtext, icon: Icon, color }) => (
    <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-5 flex items-start justify-between hover:shadow-md transition-shadow">
        <div>
            <p className="text-sm font-medium text-gray-500 mb-1">{title}</p>
            <h3 className="text-2xl font-bold text-gray-900">{value}</h3>
            {subtext && <p className={`text-xs mt-2 ${color}`}>{subtext}</p>}
        </div>
        <div className={`p-2 rounded-lg bg-gray-50 text-gray-600`}>
            <Icon size={20} />
        </div>
    </div>
);

const MetricsPanel = ({ summary, changePoints }) => {
    if (!summary) return null;

    const cp = changePoints[0] || {};
    const regimeChange = cp.mean_after && cp.mean_before
        ? ((cp.mean_after - cp.mean_before) / cp.mean_before * 100).toFixed(1)
        : 0;

    const isPositive = regimeChange > 0;

    return (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
            <MetricCard
                title="Average Price"
                value={`$${summary.avg_price}`}
                subtext="Across full period (1987-2022)"
                icon={BarChart3}
                color="text-gray-600"
            />
            <MetricCard
                title="Market Volatility"
                value={`${(summary.volatility * 100).toFixed(1)}%`}
                subtext="Annualized standard deviation"
                icon={Activity}
                color="text-orange-600"
            />
            <MetricCard
                title="Active Regime"
                value="Post-2014"
                subtext={`Since detected break on ${cp.date}`}
                icon={TrendingUp}
                color="text-blue-600"
            />
            <MetricCard
                title="Regime Shift"
                value={`${isPositive ? '+' : ''}${regimeChange}%`}
                subtext={`Mean price change after ${cp.date?.split('-')[0]}`}
                icon={ArrowRight}
                color={isPositive ? "text-green-600" : "text-red-600"}
            />
        </div>
    );
};

export default MetricsPanel;
