-- -------------------------------
-- Primary Keys
-- -------------------------------

-- games table
ALTER TABLE games
ADD CONSTRAINT pk_games PRIMARY KEY ("Title_normalized");

-- vgsales table
ALTER TABLE vgsales
ADD CONSTRAINT pk_vgsales PRIMARY KEY ("Name_normalized", "Platform", "Year");

-- game_sales table (merged)
ALTER TABLE games_sales
ADD CONSTRAINT pk_game_sales PRIMARY KEY ("Title_normalized", "Platform", "Year");

-- -------------------------------
-- Foreign Keys
-- -------------------------------

-- game_sales -> games
ALTER TABLE games_sales
ADD CONSTRAINT fk_game_sales_games
FOREIGN KEY ("Title_normalized")
REFERENCES games("Title_normalized")
ON UPDATE CASCADE
ON DELETE CASCADE;

-- game_sales -> vgsales
ALTER TABLE games_sales
ADD CONSTRAINT fk_game_sales_vgsales
FOREIGN KEY ("Name_normalized", "Platform", "Year")
REFERENCES vgsales("Name_normalized", "Platform", "Year")
ON UPDATE CASCADE
ON DELETE CASCADE;

