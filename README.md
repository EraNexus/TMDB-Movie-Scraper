# TMDB-Movie-Scraper
Final project for my Data Collection and Visualization class, written in Python.

Step-by-step tutorial on how to run the program:

1. Open the project in PyCharm, VSCode, or any code editor that supports Python
2. Make sure these libraries are installed by typing this into the terminal:
    > pip install requests pandas matplotlib seaborn
3. Open the Python file named "tmdb_scraper.py"
4. Run the program by typing this into the terminal:
    > python tmdb_scraper.py
5. Wait 1-2 minutes for scraping
6. By the end of the run, the program will have produced:
    a. two .csv files
    b. four .png files

# Key Findings

This final project focuses around observing the relationships between data points for movie statistics. Using TMDB (The Movie Database) and its API, attributes such as vote count, popularity, release date, and genre were scraped across 2,000 movie entries to plot these relationships in order to visualize trends and potential correlation. The graphs that were produced were then used to conclude the results of a hypothesis.

	For the project, various libraries were imported to efficiently scrape and plot data. Requests was used to interact with the TMDB API and fetch multiple pages of movies, as well as to gather genre mappings. This data was then stored and manipulated using Pandas, which cleaned the data and then organized it into a dataframe. For example, release dates were converted into datetime objects and then the year was extracted to produce a graph showing the relationship between release year and popularity. Lastly, Matplotlib and Seaborn were utilized in generating bar charts, scatter plots, line plots, and violin plots.
	
	Four graphs were made over the course of the code. First, a bar plot graphing genre vs popularity, which explored which movie genres were the most popular. Then a scatter plot was created to visualize the relationship between vote count and a movie’s ratings, to see if there was any correlation between the number of ratings and how well-received the movie was. The third graph was a line plot which displayed the trend of how popular movies were on average based on their release year. Finally, a Seaborn violin graph was generated to plot the distribution of ratings between different genres. All these graphs were made to explore and understand relationships and trends between data points.
	
	Overall, this project ended up being largely successful. Multiple valuable graphs were produced and showed trends. The project only fell short in a couple ways, one being gathering other data points such as revenue and budget, which were stored in different ways than the ones that were collected. But nevertheless, this project shows how data collection and visualization can be used to produce meaningful conclusions about patterns within the TMDB website as well as the film industry. It highlights how much of an asset data collection can be when attempting to predict future trends.
