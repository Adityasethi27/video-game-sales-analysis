# Video Game Sales Analysis

An exploratory data analysis of 16,000+ video games, examining which genres, publishers, and platforms drove the highest global sales.

## Dataset
The dataset contains 16,598 games with details on platform, publisher, year, genre, and regional/global sales. Rows missing Year or Publisher (~2% of the data) were dropped rather than filled, since neither value could be reasonably estimated without inventing false data.

## Key Findings

**Genre — Action leads:** The Action genre was the highest-selling, with 1,722.84M units sold globally, ahead of Sports and Shooter.
![Sales by genre](sales_by_genre.png)

**Publisher — Nintendo leads:** Nintendo was the top publisher with 1,784.43M in global sales, well ahead of Electronic Arts and Activision.
![Sales by publisher](sales_by_publishers.png)

**Platform — PS2 leads:** The PlayStation 2 was the best-selling platform at 1,233.46M units, followed by the Xbox 360 and PS3.
![Sales by platform](sales_by_platform.png)

## Tools
Python · pandas · matplotlib