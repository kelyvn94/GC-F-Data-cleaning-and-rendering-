import pandas as pd
import plotly.graph_objects as go

# Step 1: Load CSV with tab separator and first row as header
df = pd.read_csv("gold_raw.csv", sep="\t", header=0)

# Step 2: Strip column names and remove empty/extra columns
df.columns = df.columns.str.strip()
columns_needed = ["Date", "Open", "High", "Low", "Close", "Volume"]
df = df[columns_needed]

# Step 3: Remove quotes and commas from numeric columns
for col in ["Open", "High", "Low", "Close", "Volume"]:
    df[col] = df[col].astype(str).str.replace('"','').str.replace(',','')
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Step 4: Drop any rows with NaN
df.dropna(inplace=True)

# Step 5: Convert Date column to datetime and set as index
df["Date"] = pd.to_datetime(df["Date"])
df.set_index("Date", inplace=True)
df.sort_index(inplace=True)

# df.to_csv("gold_cleaned.csv", index = True)

# print("Cleaned and sorted CSV saved as 'gold_cleaned.csv'.")
# Step 6: Check cleaned data
# print("Columns after cleaning:", df.columns.tolist())
# print(df.head())
# print(df.info())




# ------------------------
# Step 2: Plot Candlestick + Volume
# ------------------------
# df_plot = df.tail(500).iloc[::2] #Last 500 rows
# fig = go.Figure()

# # Candlestick chart
# fig.add_trace(go.Candlestick(
#     x=df.index,
#     open=df['Open'],
#     high=df['High'],
#     low=df['Low'],
#     close=df['Close'],
#     name="Price"
# ))

# # Volume chart
# fig.add_trace(go.Bar(
#     x=df.index,
#     y=df['Volume'],
#     name="Volume",
#     yaxis="y2",
#     opacity=0.3
# ))

# # Layout settings
# fig.update_layout(
#     title="Gold (XAU/USD) Candlestick Chart with Volume",
#     xaxis_title="Date",
#     yaxis_title="Price",
#     yaxis2=dict(
#         title="Volume",
#         overlaying="y",
#         side="right",
#         showgrid=False,
#         position=1
#     ),
#     xaxis_rangeslider_visible=False
# )

# # Show the chart
# fig.show()


# df.reset_index(inplace=True)

# df_export = df[['Date','Open','High','Low','Close','Volume']].copy()

# # Rename columns to match TradingView format
# df_export.rename(columns={
#     'Date': 'time',
#     'Open': 'open',
#     'High': 'high',
#     'Low': 'low',
#     'Close': 'close',
#     'Volume': 'volume'
# }, inplace=True)

# # Convert date to string YYYY-MM-DD
# df_export['time'] = df_export['time'].dt.strftime('%Y-%m-%d')

# df_export.to_json("gold_cleaned.json", orient="records")

# print("TradingView-ready JSON created.")