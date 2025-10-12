-- =======================================
-- INDEXES FOR games TABLE
-- =======================================
CREATE INDEX idx_games_genres ON games USING btree ("Genres");
CREATE INDEX idx_games_rating ON games USING btree ("Rating");
CREATE INDEX idx_games_release_date ON games ("Release_Date");
CREATE INDEX idx_games_total_interactions ON games ("Total_Interactions" DESC);

-- =======================================
-- INDEXES FOR vgsales TABLE
-- =======================================
CREATE INDEX idx_vgsales_platform ON vgsales ("Platform");
CREATE INDEX idx_vgsales_genre ON vgsales ("Genre");
CREATE INDEX idx_vgsales_publisher ON vgsales ("Publisher");
CREATE INDEX idx_vgsales_global_sales ON vgsales ("Global_Sales" DESC);

-- =======================================
-- INDEXES FOR game_sales (MERGED) TABLE
-- =======================================
-- For joining and filtering
CREATE INDEX idx_game_sales_title_normalized ON game_sales ("Title_normalized");
CREATE INDEX idx_game_sales_platform_year ON game_sales ("Platform", "Year");
CREATE INDEX idx_game_sales_genre ON game_sales ("Genre");
CREATE INDEX idx_game_sales_publisher ON game_sales ("Publisher");
CREATE INDEX idx_game_sales_sales_interactions ON game_sales ("Global_Sales" DESC, "Total_Interactions" DESC);
