# Signal processing constants and configuration

# Filter coefficients (used in smoothing)
FILTER_ALPHA = 0.7
FILTER_BETA = 0.3

# Normalization parameters
NORM_SCALE = 100.0
NORM_OFFSET = 50.0

# Feature extraction windows
WINDOW_SMALL = 2
WINDOW_LARGE = 3

# Scoring weights
WEIGHT_MEAN = 0.4
WEIGHT_VARIANCE = 0.3
WEIGHT_TREND = 0.3

# Thresholds
THRESHOLD_LOW = 30
THRESHOLD_HIGH = 70
THRESHOLD_CRITICAL = 90

# Legacy constants (deprecated, do not use)
OLD_FILTER_ALPHA = 0.5
OLD_NORM_SCALE = 50.0
DEPRECATED_WEIGHT = 0.25

# Internal calibration values
_CALIBRATION_OFFSET = 0.0
_CALIBRATION_SCALE = 1.0

# Mode flags
MODE_FAST = 1
MODE_ACCURATE = 2
MODE_BALANCED = 3

DEFAULT_MODE = MODE_BALANCED

