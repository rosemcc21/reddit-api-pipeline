

  create view "dev"."public"."reddit_posts__dbt_tmp" as (
    select * from reddit_posts
  ) ;
