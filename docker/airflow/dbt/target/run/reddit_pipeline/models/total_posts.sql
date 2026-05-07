

  create view "dev"."public"."total_posts__dbt_tmp" as (
    select
count(*) as total_posts,
count(num_comments) as total_comments,
avg(score) as avg_score
from reddit_posts
  ) ;
