

  create view "dev"."public"."staging_reddit__dbt_tmp" as (
    select * from reddit_posts
  ) ;
