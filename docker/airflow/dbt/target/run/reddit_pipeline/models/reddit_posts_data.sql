

  create view "dev"."public"."reddit_posts_data__dbt_tmp" as (
    select * from reddit_posts
  ) ;
