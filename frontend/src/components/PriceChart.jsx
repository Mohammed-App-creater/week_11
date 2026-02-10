import React from 'react';
import { AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, ReferenceLine } from 'recharts';

const PriceChart = ({ data, changePoints, events, selectedEvent }) => {
    // Format Date for axis
    const formatDate = (dateStr) => {
        const date = new Date(dateStr);
        return date.getFullYear();
    };

    const CustomTooltip = ({ active, payload, label }) => {
        if (active && payload && payload.length) {
            return (
                <div className="bg-white p-3 border border-gray-200 shadow-lg rounded-lg text-sm">
                    <p className="font-bold text-gray-900 mb-1">{label}</p>
                    <p className="text-blue-600">Price: <span className="font-mono">${payload[0].value.toFixed(2)}</span></p>
                </div>
            );
        }
        return null;
    };

    return (
        <ResponsiveContainer width="100%" height="100%">
            <AreaChart
                data={data}
                margin={{ top: 10, right: 10, left: 0, bottom: 0 }}
            >
                <defs>
                    <linearGradient id="colorPrice" x1="0" y1="0" x2="0" y2="1">
                        <stop offset="5%" stopColor="#2563eb" stopOpacity={0.1} />
                        <stop offset="95%" stopColor="#2563eb" stopOpacity={0} />
                    </linearGradient>
                </defs>
                <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#e5e7eb" />
                <XAxis
                    dataKey="date"
                    tickFormatter={formatDate}
                    minTickGap={50}
                    axisLine={false}
                    tick={{ fill: '#6b7280', fontSize: 12 }}
                />
                <YAxis
                    domain={['auto', 'auto']}
                    axisLine={false}
                    tick={{ fill: '#6b7280', fontSize: 12 }}
                    tickFormatter={(value) => `$${value}`}
                />
                <Tooltip content={<CustomTooltip />} />

                {/* Main Price Area */}
                <Area
                    type="monotone"
                    dataKey="price"
                    stroke="#2563eb"
                    strokeWidth={2}
                    fillOpacity={1}
                    fill="url(#colorPrice)"
                    isAnimationActive={false}
                />

                {/* Change Points */}
                {changePoints.map((cp, idx) => (
                    <ReferenceLine
                        key={idx}
                        x={cp.date}
                        stroke="#dc2626"
                        strokeDasharray="5 5"
                        label={{
                            value: 'Structural Break',
                            position: 'insideTopLeft',
                            fill: '#dc2626',
                            fontSize: 12
                        }}
                    />
                ))}

                {/* Highlight Selected Event */}
                {selectedEvent && (
                    <ReferenceLine
                        x={selectedEvent.event_date}
                        stroke="#ca8a04"
                        strokeWidth={2}
                        label={{
                            value: selectedEvent.event_name,
                            position: 'insideTopRight',
                            fill: '#ca8a04',
                            fontSize: 12,
                            fontWeight: 'bold'
                        }}
                    />
                )}
            </AreaChart>
        </ResponsiveContainer>
    );
};

export default PriceChart;
