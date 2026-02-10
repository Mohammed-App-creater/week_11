import React from 'react';
import { Info } from 'lucide-react';

const Narrative = ({ changePoint }) => {
    if (!changePoint) return null;

    return (
        <div className="bg-blue-50 rounded-xl border border-blue-100 p-6">
            <div className="flex items-start gap-4">
                <div className="p-2 bg-blue-100 rounded-lg text-blue-600 mt-1">
                    <Info size={24} />
                </div>
                <div>
                    <h3 className="text-lg font-bold text-gray-900 mb-2">
                        Analytical Insight: The {changePoint.date.split('-')[0]} Structural Break
                    </h3>
                    <p className="text-gray-700 leading-relaxed mb-4">
                        Our Bayesian analysis identified a significant regime shift on <strong>{changePoint.date}</strong>.
                        Before this point, the market maintained an average price level of <strong>${changePoint.mean_before}</strong>.
                        Following the break, the mean price shifted to <strong>${changePoint.mean_after}</strong>,
                        representing a <strong>{((changePoint.mean_after - changePoint.mean_before) / changePoint.mean_before * 100).toFixed(1)}%</strong> change.
                    </p>
                    <div className="bg-white bg-opacity-60 p-4 rounded-lg border border-blue-100">
                        <h4 className="text-sm font-bold text-gray-900 uppercase tracking-wide mb-1">Potential Drivers</h4>
                        <p className="text-sm text-gray-600">
                            {changePoint.description || "This period coincides with major shifts in OPEC policy and global supply dynamics. The decline aligns temporally with the 2014-2016 price collapse driven by US shale oversupply and OPEC's decision to maintain production output."}
                        </p>
                    </div>
                </div>
            </div>
        </div>
    );
};

export default Narrative;
