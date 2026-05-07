select
created_utc,
count(*) as total_posts,
avg(score) as avg_score,
avg(num_comments) as avg_comments
from reddit_posts
group by 1
