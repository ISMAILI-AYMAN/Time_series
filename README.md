# Time Series Forecasting Project

A comprehensive time series forecasting project implementing multiple statistical and deep learning models for time series prediction.

## Project Overview

This project explores various time series forecasting approaches, including traditional statistical methods (AR, MA, ARIMA) and modern deep learning architectures (MLP, RNN, LSTM, BiLSTM, Conv1D). The project also includes work on the M5 forecasting competition.

## Project Structure

```
.
├── README.md
├── compress_csv.py              # Utility script to compress CSV files
├── csv_data.zip                 # Compressed CSV data files
├── M5/                          # M5 Forecasting Competition
│   └── M5.ipynb
├── TS_ISMAILI_AYMAN/
│   ├── TS_ISMAILIAYMAN/         # Traditional Statistical Models
│   │   ├── TS.ipynb             # AR, MA, ARIMA models
│   │   └── model_performance.csv
│   └── DEEPTS_ISMAILIAYMAN/     # Deep Learning Models
│       ├── deepTS.ipynb         # MLP, RNN, LSTM, BiLSTM, Conv1D models
│       ├── model_metrics.csv
│       ├── linear_regression_model.pkl
│       ├── mlp_model.pkl
│       ├── rnn_model.pkl
│       ├── lstm_model.pkl
│       ├── bilstm_model.pkl
│       └── conv1d_model.pkl
└── .gitignore
```

## Models Implemented

### Traditional Statistical Models
- **AR (Autoregressive)**: AR(1) through AR(5)
- **MA (Moving Average)**: MA(1) through MA(5)
- **ARIMA**: Various ARIMA configurations including:
  - ARIMA(1,0,1), ARIMA(1,1,1), ARIMA(2,1,1)
  - ARIMA(1,1,2), ARIMA(2,1,2), ARIMA(1,0,2), ARIMA(2,0,1)

### Deep Learning Models
- **Linear Regression**: Baseline regression model
- **MLP (Multi-Layer Perceptron)**: Feedforward neural network
- **RNN (Recurrent Neural Network)**: Simple RNN architecture
- **LSTM (Long Short-Term Memory)**: LSTM with return sequences
- **BiLSTM (Bidirectional LSTM)**: Bidirectional LSTM architecture
- **Conv1D**: 1D Convolutional layers combined with LSTM

## Model Performance

### Deep Learning Models Performance
Based on `model_metrics.csv`:

| Model   | Final Loss      | Final MAE      |
|---------|----------------|----------------|
| MLP     | 248.11         | 13.32          |
| RNN     | 1,511,057.75   | 1,088.71       |
| LSTM    | 1,507,435.00   | 1,087.04       |
| BiLSTM  | 1,477,448.25   | 1,073.15       |
| Conv1D  | 1,506,681.88   | 1,086.69       |

**Note**: MLP shows significantly better performance on this dataset compared to recurrent architectures.

### Traditional Models Performance
Based on `model_performance.csv`, the best performing models include:
- **AR(5)**: Train RMSE: 7.93, Test RMSE: 15.65
- **ARIMA(1,1,2)**: Train RMSE: 17.28, Test RMSE: 10.21
- **ARIMA(2,1,1)**: Train RMSE: 17.38, Test RMSE: 11.98

## Requirements

### Python Packages
- `numpy`
- `pandas`
- `matplotlib`
- `scikit-learn`
- `tensorflow` / `keras`
- `statsmodels`
- `scipy`
- `joblib`

### Installation
```bash
pip install numpy pandas matplotlib scikit-learn tensorflow statsmodels scipy joblib
```

## Usage

### Running the Notebooks

1. **Traditional Time Series Models**:
   ```bash
   jupyter notebook TS_ISMAILI_AYMAN/TS_ISMAILIAYMAN/TS.ipynb
   ```

2. **Deep Learning Models**:
   ```bash
   jupyter notebook TS_ISMAILI_AYMAN/DEEPTS_ISMAILIAYMAN/deepTS.ipynb
   ```

3. **M5 Competition**:
   ```bash
   jupyter notebook M5/M5.ipynb
   ```

### Compressing CSV Files

The project includes a utility script to compress CSV files while preserving directory structure:

```bash
python compress_csv.py
```

This script:
- Finds all CSV files in the project
- Excludes files in `TS_ISMAILI_AYMAN` directory (tracked separately)
- Creates `csv_data.zip` with preserved directory structure
- Displays compression statistics

## Data

The project works with synthetic time series data generated with:
- Trend component: Linear trend (β₀ + β₁t)
- Seasonality: Sinusoidal pattern with period P=12
- Noise: Gaussian noise with standard deviation σ=5

Time series length: 1000 data points

## Model Training Details

### Deep Learning Models
- **Window Size**: 10 time steps
- **Batch Size**: 32
- **Epochs**: 20 (with early stopping)
- **Optimizer**: Adam
- **Loss Function**: MSE (Mean Squared Error)
- **Metrics**: MAE (Mean Absolute Error)
- **Early Stopping**: Patience of 5 epochs

### Data Split
- Training set: 997 samples
- Test set: 1 sample (for final evaluation)

## Saved Models

All trained models are saved as `.pkl` files in `TS_ISMAILI_AYMAN/DEEPTS_ISMAILIAYMAN/`:
- `linear_regression_model.pkl`
- `mlp_model.pkl`
- `rnn_model.pkl`
- `lstm_model.pkl`
- `bilstm_model.pkl`
- `conv1d_model.pkl`

## Results and Metrics

Model performance metrics are saved in:
- `TS_ISMAILI_AYMAN/DEEPTS_ISMAILIAYMAN/model_metrics.csv` - Deep learning models
- `TS_ISMAILI_AYMAN/TS_ISMAILIAYMAN/model_performance.csv` - Traditional statistical models

## Notes

- The project uses synthetic time series data for demonstration purposes
- Model performance may vary with different datasets
- MLP model shows superior performance on this particular dataset
- Recurrent models (RNN, LSTM, BiLSTM) may require data normalization or different hyperparameters for optimal performance

## Author

AYMAN ISMAILI

## License

This project is for educational and research purposes.
