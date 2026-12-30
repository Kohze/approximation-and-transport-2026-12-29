# 19 · Accuracy profiles at a prescribed trajectory

The main theorem gives simultaneous Hausdorff and packing dimensions in a sublinear class. The pair at each label belongs to a region cut out by terminal intervals. The functions must be ordered in each coordinate. A separate theorem gives the dimensions of the set of centres. These results depend on the resolution formula in draft 17.

## Reproducible checks

Run in this directory with assertions enabled in Python 3. Keep the 18-Windows directory as a sibling for its exact rational simplex.

```
python rotation.py --max-k 137 --den 9
python periodic.py triangle.json
python periodic.py --trials 1600 --grid 6 --exhaust 4 --largest 9
```

The first check constructs every legal rotation of the indicated sizes and counts scores directly on the nine equal subintervals of a step. At thresholds with denominator nine the gap crossings occur at subinterval boundaries.

The second computes a polygon from the phase rates in the example. Replace the three arrays in triangle.json to analyze a different periodic example. Include both time 1 and the period ratio in the first array. Rate arrays give constant values for each intervening segment. The program accepts exact fractional strings and rational numbers, and assumes the supplied rates. It does not infer a template from them.

The third cross-check compares polygon membership with direct rational programming at phase vertices. The direct programs bound increments between the supplied rates and constrain the final value to be the period ratio times the first. They omit the terminal-interval inequalities. For separate lower and upper tests they also pin an extremal phase selected by linear interpolation. Joint checks enforce derivative order for three labels. Every program verifies a certificate with the original constraints. Test inputs include arbitrary ordered rate pairs, whether or not a template realizes them.

Envelope.lean in the shared checks directory proves order of the increments and bounds for the envelope under hypotheses stated in that module. The infinite scheduling argument and underlying dimension theorems remain for independent review.
