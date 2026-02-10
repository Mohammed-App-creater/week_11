import React, { useState } from 'react';
import { Filter, Calendar } from 'lucide-react';

const EventExplorer = ({ events, onSelectEvent, selectedEvent }) => {
    const [filterType, setFilterType] = useState('All');

    const eventTypes = ['All', ...new Set(events.map(e => e.event_type))];

    const filteredEvents = filterType === 'All'
        ? events
        : events.filter(e => e.event_type === filterType);

    return (
        <div className="bg-white rounded-xl shadow-sm border border-gray-200 h-full flex flex-col">
            <div className="p-4 border-b border-gray-100">
                <h3 className="font-bold text-gray-900 flex items-center gap-2">
                    <Calendar size={18} />
                    Event Explorer
                </h3>
                <div className="mt-3 flex overflow-x-auto gap-2 pb-1 scrollbar-hide">
                    {eventTypes.map(type => (
                        <button
                            key={type}
                            onClick={() => setFilterType(type)}
                            className={`px-3 py-1 text-xs rounded-full whitespace-nowrap transition-colors ${filterType === type
                                    ? 'bg-blue-100 text-blue-700 font-medium'
                                    : 'bg-gray-100 text-gray-600 hover:bg-gray-200'
                                }`}
                        >
                            {type}
                        </button>
                    ))}
                </div>
            </div>

            <div className="flex-1 overflow-y-auto max-h-[500px] p-2 space-y-2">
                {filteredEvents.map((event, idx) => (
                    <div
                        key={idx}
                        onClick={() => onSelectEvent(event)}
                        className={`p-3 rounded-lg border cursor-pointer transition-all ${selectedEvent === event
                                ? 'border-blue-500 bg-blue-50 ring-1 ring-blue-500'
                                : 'border-gray-100 hover:border-blue-300 hover:bg-gray-50'
                            }`}
                    >
                        <div className="flex justify-between items-start mb-1">
                            <span className="text-xs font-mono text-gray-500">{event.event_date}</span>
                            <span className={`text-[10px] uppercase font-bold px-1.5 py-0.5 rounded ${event.event_type === 'Geopolitical' ? 'bg-orange-100 text-orange-700' :
                                    event.event_type === 'Economic' ? 'bg-purple-100 text-purple-700' :
                                        'bg-gray-100 text-gray-700'
                                }`}>
                                {event.event_type}
                            </span>
                        </div>
                        <h4 className="text-sm font-semibold text-gray-900 leading-tight mb-1">{event.event_name}</h4>
                        <p className="text-xs text-gray-600 line-clamp-2">{event.description}</p>
                    </div>
                ))}
            </div>
        </div>
    );
};

export default EventExplorer;
