import React, { useState, useEffect } from 'react';
import { getPrices, getEvents, getChangePoints, getSummary } from './services/api';
import PriceChart from './components/PriceChart';
import MetricsPanel from './components/MetricsPanel';
import EventExplorer from './components/EventExplorer';
import Narrative from './components/Narrative';

function App() {
    const [prices, setPrices] = useState([]);
    const [events, setEvents] = useState([]);
    const [changePoints, setChangePoints] = useState([]);
    const [summary, setSummary] = useState(null);
    const [loading, setLoading] = useState(true);
    const [selectedEvent, setSelectedEvent] = useState(null);

    useEffect(() => {
        const fetchData = async () => {
            try {
                const [pricesData, eventsData, cpData, summaryData] = await Promise.all([
                    getPrices(),
                    getEvents(),
                    getChangePoints(),
                    getSummary()
                ]);

                setPrices(pricesData);
                setEvents(eventsData);
                setChangePoints(cpData);
                setSummary(summaryData);
            } catch (error) {
                console.error("Failed to load dashboard data", error);
            } finally {
                setLoading(false);
            }
        };

        fetchData();
    }, []);

    if (loading) {
        return (
            <div className="flex items-center justify-center h-screen bg-gray-50">
                <div className="text-xl font-semibold text-blue-600 animate-pulse">
                    Loading Analytics Dashboard...
                </div>
            </div>
        );
    }

    return (
        <div className="min-h-screen bg-gray-100 text-gray-900 font-sans">
            {/* Header */}
            <header className="bg-white shadow-sm sticky top-0 z-10">
                <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4 flex justify-between items-center">
                    <div className="flex items-center gap-2">
                        <div className="w-8 h-8 bg-blue-600 rounded-md flex items-center justify-center text-white font-bold">B</div>
                        <h1 className="text-xl font-bold text-gray-900">Birhan Energies <span className="text-gray-500 font-normal">| Market Intelligence</span></h1>
                    </div>
                    <div className="text-sm text-gray-500">
                        Brent Oil Analysis (1987-2022)
                    </div>
                </div>
            </header>

            <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
                {/* Top Summary Metrics */}
                <section className="mb-8">
                    <MetricsPanel summary={summary} changePoints={changePoints} />
                </section>

                <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
                    {/* Main Chart Area */}
                    <div className="lg:col-span-2 space-y-8">
                        <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
                            <div className="flex justify-between items-center mb-6">
                                <h2 className="text-lg font-bold text-gray-900">Historical Price Dynamics & Structural Breaks</h2>
                                <div className="flex gap-2">
                                    <span className="text-xs px-2 py-1 bg-blue-100 text-blue-800 rounded-full">Observed Prices</span>
                                    <span className="text-xs px-2 py-1 bg-red-100 text-red-800 rounded-full">Change Points</span>
                                </div>
                            </div>
                            <div className="h-[400px]">
                                <PriceChart
                                    data={prices}
                                    changePoints={changePoints}
                                    events={events}
                                    selectedEvent={selectedEvent}
                                />
                            </div>
                        </div>

                        {/* Narrative / Context */}
                        <Narrative changePoint={changePoints[0]} />
                    </div>

                    {/* Sidebar: Event Explorer */}
                    <div className="lg:col-span-1">
                        <EventExplorer
                            events={events}
                            onSelectEvent={setSelectedEvent}
                            selectedEvent={selectedEvent}
                        />
                    </div>
                </div>
            </main>
        </div>
    );
}

export default App;
