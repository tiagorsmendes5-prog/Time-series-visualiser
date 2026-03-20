import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()

# Import data (Make sure to parse dates. Consider setting index column to 'date'.)
df = pd.read_csv('fcc-forum-pageviews.csv',index_col='date',parse_dates=True)

# Clean data
df = df[(df['value']<= df['value'].quantile(0.975))&(df['value']>= df['value'].quantile(0.025))]

def draw_line_plot():
    #Draw line plot
    fig, ax = plt.subplots(figsize=(13, 7))

    df.plot.line(title='Daily freeCodeCamp Forum Page Views 5/2016-12/2019',ax=ax,xlabel='Date',ylabel='Page Views', color='red',legend=False)

    # Save image and return fig (don't change this part)
    fig.savefig('line_plot.png')
    return fig

def draw_bar_plot():
    # Copy and modify data for monthly bar plot.  legend='months'  
    df_bar = df.copy(deep=True)
    df_bar['Month'] =df_bar.index.month_name()
    df_bar['Years']=df_bar.index.year
    df_bar = df_bar.groupby(['Years', 'Month'])['value'].mean().unstack()
    df_bar=df_bar[['January','February','March','April','May','June','July','August','September','October','November','December']]
    

    # Draw bar plot
    fig, ax = plt.subplots(figsize=(8, 7))

    df_bar.plot.bar(ax=ax,xlabel='Years',ylabel='Average Page Views',legend=True)

    # Save image and return fig (don't change this part)
    fig.savefig('bar_plot.png')
    return fig

def draw_box_plot():
    # Prepare data for box plots (this part is done!)
    df_box = df.copy()
    df_box.reset_index(inplace=True)
    df_box['year'] = [d.year for d in df_box.date]
    df_box['month'] = [d.strftime('%b') for d in df_box.date]

    # Draw box plots (using Seaborn)
    fig, (ax1,ax2) = plt.subplots(nrows=1 , ncols=2, figsize=(21, 8))

    sns.boxplot(ax=ax1, x=df_box['year'], y=df_box['value'],palette='Set1')
    sns.boxplot(data=df_box,ax=ax2, x=df_box['month'], y=df_box['value'], order=['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'], palette='Set2')
    
    ax1.set_title('Year-wise Box Plot (Trend)')
    ax1.set_xlabel('Year')
    ax1.set_ylabel('Page Views')

    ax2.set_title('Month-wise Box Plot (Seasonality)')
    ax2.set_xlabel('Month')
    ax2.set_ylabel('Page Views')


    # Save image and return fig (don't change this part)
    fig.savefig('box_plot.png')
    return fig
